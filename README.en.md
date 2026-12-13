# lilia · 2026 Recap

[日本語](./README.ja.md) · [English](./README.en.md) · [中文](./README.md)

**[View online](https://moggien.github.io/lilia-2026-recap/?lang=en)**

[日本語で見る](https://moggien.github.io/lilia-2026-recap/?lang=ja) · [View in English](https://moggien.github.io/lilia-2026-recap/?lang=en) · [中文版](https://moggien.github.io/lilia-2026-recap/?lang=zh)

## About lilia

Be sure to follow lilia — she's a singing-focused VTuber!

- **YouTube**　[@lilia_oxo](https://www.youtube.com/@lilia_oxo)
- **X / Twitter**　[@lilia\_oxo](https://x.com/lilia_oxo)
- **First Original Song MV**　[Anyway I Want / lilia](https://www.youtube.com/watch?v=Xz9SsGCdJMY)

## Public Setlist & Data Scope

**lilia_oxo_歌った曲(公開バージョン)**　[Google Sheets](https://docs.google.com/spreadsheets/d/1DkQNtQLk5vko9EHRcebpNWIExX7xZQ-QAaBsxq3eU1U/edit?usp=sharing)

This continuously updated public spreadsheet logs the songs lilia has sung on stream. Bookmark it anytime you want to look up a specific performance or jump straight to a timestamp.

This recap covers **2026.01.01 – 2026.11.30**, spanning **58 streams** with singing, **629 performances**, and **388 distinct songs** (including songs sung outside dedicated karaoke streams).

Because the log is maintained manually, minor errors may occur. If you spot a mistake in a song title, timestamp, or stat, feel free to report it via [GitHub Issues](https://github.com/MoggieN/lilia-2026-recap/issues) or the contact below (including the stream date and timestamp helps a lot).

## Unofficial Notice, Translations & Rights

This is an unofficial, non-profit tribute site made by a fan. It has no official affiliation with lilia or her representatives. The site runs no ads, accepts no tips, and serves no commercial purpose.

Neither the Japanese nor the English text has been proofread by a native speaker, so some phrasing may sound unnatural or contain translation errors. Corrections are always welcome.

Copyright in all screenshots, embedded videos, event artwork, and songs belongs to their respective rights holders. If lilia, her representatives, or any rights holder reaches out, I will promptly modify or remove the material in question.

**Contact**　[GitHub Issues](https://github.com/MoggieN/lilia-2026-recap/issues) · [@Nicholas_Moggie](https://x.com/Nicholas_Moggie)

## Features & URL Shortcuts

- **Home**　Defaults to Japanese, with language switching (Japanese, English, Chinese) available on the homepage and in the top-right menu.
- **Timeline**　A 10-page recap of the year, supporting both manual browsing and autoplay mode.
- **Song Quiz**　8 questions with chart-backed reveals and a title card based on your score.
- **Song Stats**　Explore total singing time, new vs. returning songs, and monthly breakdowns.

Click any thumbnail or listen button with a play icon to open the built-in YouTube player right at that timestamp.

| Section | URL Parameter |
| --- | --- |
| 日本語 / English / 中文 | [?lang=ja](https://moggien.github.io/lilia-2026-recap/?lang=ja) · [?lang=en](https://moggien.github.io/lilia-2026-recap/?lang=en) · [?lang=zh](https://moggien.github.io/lilia-2026-recap/?lang=zh) |
| Song Quiz | [?chapter=quiz](https://moggien.github.io/lilia-2026-recap/?chapter=quiz) |
| Song Stats | [?chapter=stats](https://moggien.github.io/lilia-2026-recap/?chapter=stats) |
| Events | [?chapter=events](https://moggien.github.io/lilia-2026-recap/?chapter=events) |
| Covers | [?chapter=covers](https://moggien.github.io/lilia-2026-recap/?chapter=covers) |
| 3D Collabs | [?chapter=collabs](https://moggien.github.io/lilia-2026-recap/?chapter=collabs) |
| Timeline Ending | [?chapter=ending](https://moggien.github.io/lilia-2026-recap/?chapter=ending) |
| Autoplay Timeline | [?mode=cinema](https://moggien.github.io/lilia-2026-recap/?mode=cinema) |

Language parameters can be combined with chapter or cinema parameters, e.g. [English Quiz](https://moggien.github.io/lilia-2026-recap/?lang=en&chapter=quiz).

## AI Usage Disclosure

AI was used strictly to assist with frontend code (including Web Audio API synthesized UI sound effects), CSS styling, and drafting/polishing the Japanese and English translations. Those translations have not been proofread by native speakers and may contain inaccuracies.

**No generative AI was used to create any artwork, voice, or music related to lilia.** All data collection, timeline curation, and original Chinese copy were done manually by the author.

## License & Asset Copyright

- **Source Code**　Project code (`index.html`, `i18n/`, etc.) is licensed under the [MIT License](./LICENSE).
- **Images & Media Assets**　All images under `assets/` and any referenced external thumbnails or videos are **excluded from the MIT License**. Rights remain with their respective holders; redistribution or commercial use without permission is prohibited.

## Privacy, Local Preview & Localization

**Privacy**　This is a purely static site with no custom backend, no third-party analytics, and no tracking cookies. `localStorage` stores only UI sound toggle, volume, and player mute preferences. Fonts, charting scripts, YouTube thumbnails, and embedded videos are served by third-party providers under their respective privacy policies.

**Local Preview**　Run the command below from the repository root and open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) (`Ctrl+C` to stop):

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Opening `index.html` directly via `file://` works for browsing, but embedded YouTube videos will not play due to the missing HTTP Referrer.

**Localization Maintenance**　Edit the `ja`, `en`, and `zh` entries in [i18n/labels.json](./i18n/labels.json) (keeping keys and placeholders like `{count}` intact), then validate and sync into `index.html`:

```sh
python3 i18n/sync.py --write
```
