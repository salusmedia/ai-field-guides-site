# AI Field Guides — Phase 2 SEO & AI-Agent Marketing Site

Static, zero-dependency, dual-tree marketing site for the complete 6-book bilingual digital field-guide catalog.

## 1. Replace Domain Placeholder Before Deploying

All canonical links, OpenGraph URLs, `JSON-LD` URLs, `robots.txt`, `sitemap.xml`, `catalog.json`, and `llms.txt` files use the placeholder:

```
https://ai-field-guides-site-production.up.railway.app
```

Replace it with your real production domain (no trailing slash) from the unzipped folder root:

```bash
# macOS / Linux
find . -type f \( -name "*.html" -o -name "*.md" -o -name "*.json" -o -name "*.txt" -o -name "*.xml" \) \
  -exec sed -i 's|https://ai-field-guides-site-production.up.railway.app|https://yourdomain.com|g' {} +
```

(On macOS BSD `sed`, use `sed -i ''` instead of `sed -i`.)

## 2. Storefront Separation Rules

- **EN tree (`/`, `/products/*`, `/catalog.json`, `/llms.txt`, `/llms-full.txt`):** Points ONLY to Whop checkout URLs (`$29` one-time) plus the optional live cost-comparator companion link on Book 4. Zero domestic storefront links.
- **ZH tree (`/zh/`, `/zh/products/*`, `/zh/catalog.json`, `/zh/llms.txt`):** Points ONLY to domestic creator-store URLs (`¥29` early-bird / `常规价 ¥49`). Zero offshore links.

## 3. One-Click Deployment Options

### Option A: Cloudflare Pages (Recommended)
1. Push the unzipped directory to a GitHub repository (or upload the ZIP directly under Cloudflare Pages -> Direct Upload).
2. Leave build command empty and set output directory to `/` (root).
3. Attach your custom domain and verify `/robots.txt`, `/sitemap.xml`, `/llms.txt`, and `/zh/index.html`.

### Option B: GitHub Pages
1. Create a public repo and commit the contents of this folder to `main`.
2. Go to **Settings -> Pages -> Deploy from a branch** (`main` / `/root`).
3. If using a project subpath (`username.github.io/repo`), replace `https://ai-field-guides-site-production.up.railway.app` with `https://username.github.io/repo`.

### Option C: Railway (Static Site)
1. Push the folder to GitHub and create a new Railway service from the repo.
2. Serve with `npx serve . -l $PORT` (or a minimal `nginx` static container).

## 4. Key Endpoints

- `/` — EN Catalog landing page (`ItemList` + `FAQPage` JSON-LD)
- `/products/<slug>.html` — 6 EN product pages (`Product` + `Offer` + `FAQPage` JSON-LD)
- `/products/<slug>.md` — 6 EN Markdown specs for CLI / RAG agents
- `/catalog.json` — EN structured JSON catalog
- `/llms.txt` — Concise EN index (`llmstxt.org` spec)
- `/llms-full.txt` — Complete EN reference text
- `/zh/index.html` — ZH Catalog landing page (CNY `¥29` JSON-LD)
- `/zh/products/<slug>.html` — 6 ZH product pages
- `/zh/products/<slug>.md` — 6 ZH Markdown specs
- `/zh/catalog.json` — ZH structured JSON catalog
- `/zh/llms.txt` — Concise ZH index
- `/robots.txt` & `/sitemap.xml` — Crawler standards
