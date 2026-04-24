#!/usr/bin/env python3
"""Aubrise website builder.

Converts Privacy / Terms / Support markdown files into styled HTML pages,
plus writes the landing page (index.html). Output goes to ./dist/ ready
for Cloudflare Pages drag-drop upload.
"""

import os
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
APPSTORE = ROOT.parent / "appstore"
SRC = ROOT / "src"
DIST = ROOT / "dist"
ICON_SRC = ROOT.parent / "design" / "icon" / "aubrise-icon-1024.png"

# ---------------------------------------------------------------------------
# Common HTML shell
# ---------------------------------------------------------------------------

HEADER = """<header class="site-header">
  <div class="container">
    <a href="/" class="site-logo">
      <img src="/icon.png" alt="Aubrise icon">
      <span>Aubrise</span>
    </a>
    <nav class="site-nav">
      <a href="/support/">Support</a>
      <a href="/privacy/">Privacy</a>
      <a href="/terms/">Terms</a>
    </nav>
  </div>
</header>
"""

FOOTER = """<footer class="site-footer">
  <div class="container">
    <div>© 2026 Aubrise · Zhen Shao · ABN 13 660 422 503</div>
    <div class="footer-legal">
      <a href="/support/">Support</a>
      <a href="/privacy/">Privacy</a>
      <a href="/terms/">Terms</a>
      <a href="mailto:hello@aubrise.com">hello@aubrise.com</a>
    </div>
  </div>
</footer>
"""


def shell(title: str, body: str, description: str = "") -> str:
    desc = description or (
        "Aubrise is a gentle morning health companion that turns your "
        "Apple Watch data into a 30-second read."
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="/icon.png">
<link rel="icon" type="image/png" href="/icon.png">
<link rel="apple-touch-icon" href="/icon.png">
<link rel="stylesheet" href="/styles.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@500;600;700&family=Noto+Serif:wght@500;600;700&display=swap" rel="stylesheet">
<title>{title}</title>
</head>
<body>
{HEADER}
<main class="page-main">
{body}
</main>
{FOOTER}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Markdown → doc page
# ---------------------------------------------------------------------------

md = markdown.Markdown(extensions=["extra", "tables", "sane_lists"])


def render_doc_page(md_path: Path, title: str) -> str:
    raw = md_path.read_text(encoding="utf-8")
    html = md.reset().convert(raw)
    body = f'<article class="doc-page">\n{html}\n</article>\n'
    return shell(f"{title} · Aubrise", body)


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------

LANDING_BODY = """
<section class="hero container">
  <img src="/icon.png" alt="Aubrise icon" class="icon-hero">
  <h1>Aubrise</h1>
  <p class="tagline">
    A gentle morning health companion.<br>
    We turn your Apple Watch data into a 30-second read —
    warm, specific to your baseline, never clinical.
  </p>
  <a href="#" class="btn-primary" aria-disabled="true" title="Coming soon">
    Download on the App Store
  </a>
  <a href="/support/" class="btn-outline">Learn more</a>
</section>

<div class="container">
  <div class="features">
    <div class="feature-card">
      <svg class="feature-icon" viewBox="0 0 40 40" width="36" height="36" fill="none" stroke="#EC6D4C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <line x1="5" y1="30" x2="35" y2="30"/>
        <path d="M12 30 a8 8 0 0 1 16 0"/>
        <line x1="20" y1="6" x2="20" y2="10"/>
        <line x1="9" y1="10" x2="11" y2="13"/>
        <line x1="31" y1="10" x2="29" y2="13"/>
        <line x1="4" y1="22" x2="7" y2="22"/>
        <line x1="36" y1="22" x2="33" y2="22"/>
      </svg>
      <h3>Morning brief</h3>
      <p>Delivered the moment you actually wake up — not a fixed alarm time. Read in 30 seconds.</p>
    </div>
    <div class="feature-card">
      <svg class="feature-icon" viewBox="0 0 40 40" width="36" height="36" fill="none" stroke="#EC6D4C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <polyline points="5 30, 13 24, 19 27, 26 16, 35 10"/>
        <circle cx="13" cy="24" r="1.6" fill="#EC6D4C" stroke="none"/>
        <circle cx="19" cy="27" r="1.6" fill="#EC6D4C" stroke="none"/>
        <circle cx="26" cy="16" r="1.6" fill="#EC6D4C" stroke="none"/>
        <circle cx="35" cy="10" r="1.6" fill="#EC6D4C" stroke="none"/>
      </svg>
      <h3>Weekly deep report</h3>
      <p>Every Sunday: sleep · heart · activity · recovery — scored against your own baseline.</p>
    </div>
    <div class="feature-card">
      <svg class="feature-icon" viewBox="0 0 40 40" width="36" height="36" fill="none" stroke="#EC6D4C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M20 5 L32 9 L32 20 Q32 29 20 35 Q8 29 8 20 L8 9 Z"/>
        <polyline points="15 20, 18 23, 25 16"/>
      </svg>
      <h3>Privacy first</h3>
      <p>Raw HealthKit data stays on your iPhone. Only anonymized summaries reach our server.</p>
    </div>
  </div>

  <div class="principle-block">
    <h2>What Aubrise is — and isn't</h2>
    <p>
      Aubrise is a wellness and information tool. It reads the data you share
      from Apple HealthKit and writes a gentle interpretation: what your
      numbers are, what the reference range looks like, what your own recent
      baseline is.
    </p>
    <p>
      <strong>Aubrise does not diagnose, predict risk, or treat anything.</strong>
      If a reading lands outside the usual range, Aubrise will gently suggest
      you mention it to your GP. That's the whole point — interpreting body
      signals is ultimately a conversation for a professional.
    </p>
  </div>

  <div class="contact-block">
    <h2>Get in touch</h2>
    <p>
      Questions, feedback, bug reports — email
      <a href="mailto:hello@aubrise.com">hello@aubrise.com</a>.<br>
      I reply personally, usually within 2 business days (Melbourne AEST/AEDT).
    </p>
  </div>
</div>
"""


def render_landing() -> str:
    return shell(
        "Aubrise · Your gentle morning health read",
        LANDING_BODY,
        description=(
            "Aubrise turns your Apple Watch data into a warm, specific, "
            "30-second morning read — anchored to your own baseline, never clinical."
        ),
    )


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build():
    # Ensure dist exists; overwrite in place (macOS workspace folders can't be rmtree'd)
    DIST.mkdir(parents=True, exist_ok=True)
    # Clean existing files (best-effort — workspace protection may block unlink)
    for p in DIST.iterdir():
        if p.is_file():
            try:
                p.unlink()
            except PermissionError:
                pass
    # Also clean old per-section directories if they exist
    for section in ("privacy", "terms", "support"):
        d = DIST / section
        if d.exists():
            for p in d.iterdir():
                if p.is_file():
                    try:
                        p.unlink()
                    except PermissionError:
                        pass

    # Root landing page
    (DIST / "index.html").write_text(render_landing(), encoding="utf-8")

    # Section pages — use directory/index.html pattern so /privacy resolves
    # to /privacy/index.html on any static host. No rewrite rules needed.
    sections = [
        ("privacy", APPSTORE / "privacy-policy.md", "Privacy Policy"),
        ("terms", APPSTORE / "terms-of-service.md", "Terms of Service"),
        ("support", APPSTORE / "support-page.md", "Support"),
    ]
    for slug, md_path, title in sections:
        section_dir = DIST / slug
        section_dir.mkdir(exist_ok=True)
        (section_dir / "index.html").write_text(
            render_doc_page(md_path, title),
            encoding="utf-8",
        )

    # Assets
    shutil.copy(SRC / "styles.css", DIST / "styles.css")
    if ICON_SRC.exists():
        shutil.copy(ICON_SRC, DIST / "icon.png")
    else:
        print(f"  WARN: icon not found at {ICON_SRC}")

    # Cloudflare Pages _redirects — pretty URLs (/privacy → /privacy.html)
    (DIST / "_redirects").write_text(
        "# Pretty URL rewrites (Cloudflare Pages)\n"
        "/privacy    /privacy.html    200\n"
        "/terms      /terms.html      200\n"
        "/support    /support.html    200\n",
        encoding="utf-8",
    )

    # Report
    print("✅ Build complete:")
    for p in sorted(DIST.iterdir()):
        size = p.stat().st_size
        print(f"  dist/{p.name:18s}  {size:>7,} bytes")


if __name__ == "__main__":
    build()
