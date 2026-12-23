# rijal-al-isnad

Software project by Ammar Studio.


---

## 🖼️ Project Snapshot

![Rijal al-Isnad cover](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=160&section=header&text=Rijal%20al-Isnad&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Rijal al-Isnad repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=rijal-al-isnad&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [💼 LinkedIn](https://www.linkedin.com/in/ammar-abdelfttah-4279b0325/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)

## Overview

An Arabic mind-map book covering 8,484 hadith narrators across 16,968 pages — two pages per narrator. Each entry visualizes the narrator's isnad chains (teachers and students) alongside biographical data, and every page is rendered programmatically to PDF with Python.

## How it is built

- Narrator data is assembled in numbered batches (the `assemble*.py` scripts at the repository root).
- `src/render.py` draws the mind-map and details pages.
- Batch PDFs are merged into the cumulative book and a phone-sized edition.

## Repository layout

- `src/render.py` — page renderer
- `assemble*.py` — per-batch data assembly scripts
- `PLAN.md` — project plan
- `AUDIT_REPORT_1_5.md` — audit notes
- `LICENSE` — license terms

## Author

Ammar — AI Engineer
