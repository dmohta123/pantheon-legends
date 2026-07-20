# Pantheon — Greatness, Catalogued

A static, data-driven showcase profiling 23 football legends and sporting icons (Pelé, Messi, Ronaldo, Ali, Bolt, and more), styled as a sleek dark "hall of fame" with live era filters. No framework, no build step — just HTML/CSS/JS you can deploy anywhere in minutes.

## Structure

- `index.html` — homepage: hero, stat row, era filter pills (client-side filtering), and card grid grouped into 4 sections
- `players/*.html` — one detail page per legend
- `style.css` — all styling (dark theme, per-card accent hue)
- `script.js` — filter-pill interactivity
- `data.json` — the source data (name, org, years, bio, career notes) for every entry
- `generate.py` — edit the `DATA` list here to add/remove/update legends, then run it to regenerate `data.json`
- `render.py` — reads `data.json` and rebuilds `index.html` + all `players/*.html`

To add a new entry: edit `DATA` in `generate.py`, then run:

```bash
python3 generate.py && python3 render.py
```

## Deploy to Vercel

**Option A — no coding, drag & drop:**
1. Go to [vercel.com/new](https://vercel.com/new) and log in (or create a free account).
2. Choose "Deploy" without a Git repo — drag this whole folder onto the page (or use "Upload").
3. Vercel auto-detects it as a static site. Click **Deploy**. You'll get a live `*.vercel.app` URL in under a minute.

**Option B — via GitHub (recommended if you'll keep editing it):**
1. Create a new GitHub repo and push this folder to it.
2. In Vercel, click **Add New → Project**, import that repo.
3. Framework preset: "Other" (no build command needed). Click **Deploy**.
4. Every future `git push` auto-redeploys.

**Option C — Vercel CLI:**
```bash
npm i -g vercel
cd this-folder
vercel login
vercel --prod
```

`generate.py`, `render.py`, and `data.json` are excluded from deployment via `.vercelignore` so only the static site ships.
