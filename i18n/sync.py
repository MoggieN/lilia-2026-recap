"""Run from any directory. Python 3; reading XLSX also requires openpyxl.
python i18n/sync.py [review.xlsx] [--write]
No workbook: rebuild embedded labels from labels.json. Without --write, validate only.
"""
import argparse,json,re
from pathlib import Path
from collections import Counter

here=Path(__file__).resolve().parent
catalog=here/"labels.json"
site=here.parent/"index.html"
start='<script type="application/json" id="recap-labels">\n'
end='\n</script>'

def fields(s):
    return Counter(re.findall(r'\{\w+\}',s))

def validate(key,row,reference):
    if set(row)!={"zh","ja","en"} or any(not isinstance(s,str) for s in row.values()):
        raise ValueError(f"{key} / expected zh, ja and en strings")
    if not row["zh"].strip():
        raise ValueError(f"{key} / missing Chinese")
    for lang,s in row.items():
        if s and (not s.strip() or fields(s)!=fields(reference) or re.search(r'[{}]',re.sub(r'\{\w+\}','',s))):
            raise ValueError(f"{key} / {lang} / expected {dict(fields(reference))}")

def apply_rows(data,rows):
    seen=set()
    for number,cells in enumerate(rows,7):
        if not any(cell is not None for cell in cells): continue
        previous,edited,key,ja,en=cells
        label=f"row {number} / {key}"
        if key not in data or key in seen:raise ValueError(f"{label} / unknown or duplicate ID")
        seen.add(key)
        row=data[key]
        # The first review workbook has no original text for the new perfect score.
        if key=="score.tier4" and row["zh"]=="满分 LILIANS":
            edited=edited or previous
            previous=row["zh"]
        if previous!=row["zh"]:raise ValueError(f"{label} / original changed")
        for lang,value in [("zh",edited),("ja",ja),("en",en)]:
            if value is None or value=="":continue
            if not isinstance(value,str) or value.startswith("="):raise ValueError(f"{label} / enter plain text")
            row[lang]=value
        validate(label,row,previous)
    # Earlier workbooks may lack the event slide and/or the new perfect score.
    missing=set(data)-seen
    events={k for k in data if k.startswith("events.")}
    if missing-{"score.tier4"} in (set(),events):return
    if seen!=set(data):raise ValueError("Missing IDs: "+", ".join(sorted(set(data)-seen)))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook",type=Path,nargs="?")
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    html=site.read_text(encoding="utf8")
    before,body=html.split(start,1)
    original,after=body.split(end,1)
    base=json.loads(original)
    data=json.loads(catalog.read_text(encoding="utf8"))
    if set(base)!=set(data):raise ValueError("Label IDs differ between HTML and JSON")
    if args.workbook:
        from openpyxl import load_workbook
        book=load_workbook(args.workbook,read_only=True,data_only=False)
        try:
            sheet=book["中文审校"]
            if sheet["F6"].value!="词条 ID":raise ValueError("Expected IDs in F")
            apply_rows(data,sheet.iter_rows(min_row=7,min_col=4,max_col=8,values_only=True))
        finally:book.close()
    for key,row in data.items():validate(key,row,base[key]["zh"])
    payload=json.dumps(data,ensure_ascii=False,indent=2).replace("<",r"\u003c")
    print(len(data),"labels;",sum(base[k]!=data[k] for k in data),"changed")
    if args.write:
        site.write_bytes((before+start+payload+end+after).encode("utf8"))
        catalog.write_bytes(payload.encode("utf8"))
    else:print("Validation only; no files written.")
if __name__=="__main__":main()
