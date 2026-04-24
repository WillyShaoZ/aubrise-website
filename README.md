# aubrise-website

Static site for **aubrise.com** — landing page + legal pages (Privacy / Terms / Support).

Served by **Cloudflare Pages** from the `dist/` folder. Every `git push` to `main` triggers an auto-deploy.

---

## Structure

```
.
├── build.py       # Local builder (reads markdown, outputs HTML to dist/)
├── src/
│   └── styles.css # CSS source
└── dist/          # 👈 Cloudflare Pages serves this folder
    ├── _redirects # Pretty URL rewrites (/privacy → /privacy.html)
    ├── icon.png
    ├── index.html
    ├── privacy.html
    ├── terms.html
    ├── support.html
    └── styles.css
```

## How to update content

The legal markdown sources live in the parent repo's `appstore/` folder (sibling of `website/`). The build script reads them at `../appstore/*.md`.

1. Edit markdown in `../appstore/privacy-policy.md` / `terms-of-service.md` / `support-page.md`
2. Rebuild:
   ```bash
   cd website
   python3 build.py
   ```
3. Commit the regenerated `dist/`:
   ```bash
   git add dist/
   git commit -m "update privacy policy"
   git push
   ```
4. Cloudflare Pages auto-deploys in 30-60 seconds.

## Cloudflare Pages config

- **Build command**: *(leave empty)*
- **Build output directory**: `dist`
- **Root directory**: `/`
- **Environment variables**: none

Cloudflare serves the pre-built files in `dist/` as-is. No Python runtime needed on Cloudflare.

## Custom domains

- `aubrise.com` → apex domain
- `www.aubrise.com` → 301 redirect to apex

Both configured in Cloudflare Pages → Custom domains.

## Local preview

```bash
cd dist
python3 -m http.server 8000
# open http://localhost:8000
```

---

Part of the Aubrise project. © 2026 Zhen Shao · ABN 13 660 422 503
