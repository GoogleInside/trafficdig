# SEO check / SEO 体检

From the repository root, run `python3 cli/trafficdig-seo-check ./public --json` for an offline HTML directory or `python3 cli/trafficdig-seo-check https://example.com --json` for a live page. No token or login is required. Read the JSON findings and suggest edits only after reviewing the source.

Directory mode never uses the network. URL mode fetches the target, direct hreflang alternates and robots/sitemap/llms files; it does not crawl every internal link. Exit 0 means no findings, 1 means findings, 2 means invalid invocation/target. Title/description character thresholds are heuristics, not search-engine guarantees. JSON-LD is syntax-checked only. Empty alt is permitted for decoration. Sitemap indexes are counted without fetching child sitemaps. No JS rendering, ranking guarantee or traffic data is provided.
