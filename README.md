# Son Nguyen, portfolio

A personal site drawn as an ink sketch: a Hanoi tea stall on the first page, then projects, experience, research, awards, skills and contact. Lines draw themselves, and visitors can draw, erase, change colours and press Redraw.

No framework, no build step for the page, no trackers, no cookies and nothing loaded from other sites.

## Run it

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. (Opening `index.html` directly does not work, because browsers refuse JavaScript modules from `file://`.)

## What is where

| Path | What it is |
| --- | --- |
| `index.html` | The words and the structure. Edit text here. |
| `assets/site.css` | The look. |
| `assets/js/site.js` | Drawing, scrolling, birds and the sketching tools. |
| `assets/js/drawings.js` | The drawings as pen strokes. Generated, do not edit. |
| `assets/js/letters.js` | The handwriting as pen strokes. |
| `Son_Nguyen_Resume.pdf`, `assets/resume.webp` | The resume, and the picture of it shown on the page. Replace both together. |
| `drawings/` | The Python code that makes every drawing. |
| `_headers` | Security headers for hosts that read this file (Cloudflare Pages, Netlify). |

## Change a drawing

```sh
cd drawings
pip install -r requirements.txt
python3 build.py store   # one script, or no name for all of them
```

## Security

The site is only static files: no server, database, login or form, so there is nothing to log in to or inject into. The content security policy in `index.html` lets the browser run only the scripts and styles in this repository.

## Credits

Handwriting: Allure by TypeSETit. Text: Be Vietnam Pro. Both under the SIL Open Font License 1.1. The figures are posed from the MakeHuman base mesh (CC0).
