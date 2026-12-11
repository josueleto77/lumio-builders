# Lumio Builders website

Static site for www.lumiobuilders.com (Roofing · Heating & Cooling · Solar & Battery, Woburn, MA).

- Edit copy in `content.py` (services), `posts.py` (guides), `projects.py` (project write-ups).
- Business details and verified trust claims live in `CONFIG` at the top of `build.py`.
- `python3 build.py` builds the production site into `docs/` (served by GitHub Pages).
- `python3 build.py --preview` builds a noindex preview into `site-preview/`.
- The estimate form is delivered by Web3Forms (`web3forms_key` in `CONFIG`).
- What the owner still needs to provide: `OWNER-CHECKLIST.md`.
