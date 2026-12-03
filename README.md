# TrafficDig — Website Traffic Checker & SEO Checker

Website traffic research for AI assistants, plus a free HTML SEO checker. [中文](README.zh-CN.md)

| Capability | Without login | Full access |
|---|---|---|
| Static HTML SEO audit | Free CLI; local directories work offline | No upgrade needed |
| New website discovery | Browse the [new websites board](https://trafficdig.com/new-sites) under the website's access rules | Pro MCP `new_sites` |
| Competitor traffic, growth and keywords | Explore [TrafficDig](https://trafficdig.com) | [Live Pro MCP](https://trafficdig.com/en/mcp), personal key, six read-only tools |

Find a candidate, compare its available traffic and keywords, then check your own site's HTML before shipping. The open-source code is MIT licensed; hosted TrafficDig data and Pro service access are separate. There is no anonymous MCP trial API.

## Website traffic analysis: what TrafficDig does

Use TrafficDig to check website traffic before choosing a niche or building a competing product. Start with the [website traffic checker](https://trafficdig.com), inspect recorded monthly visits and growth, then follow the available domain details for registration dates, top keywords and advertising/payment signals. Availability depends on the recorded domain and month; these are research signals, not verified earnings.

| Product workflow | What you can investigate | Open TrafficDig |
|---|---|---|
| Website traffic analysis and domain details | Recorded visits, growth, registration and keywords | [Example domain details](https://trafficdig.com/canva.com) |
| Monthly traffic rankings | Compare sites by recorded monthly visits | [Website traffic rankings](https://trafficdig.com/leaderboard/traffic/top) |
| Growth discovery | Look for websites gaining traffic | [Fastest-growing websites](https://trafficdig.com/fastest-growing-websites) |
| New websites by country | Explore new-site cohorts in different markets | [US new websites](https://trafficdig.com/new-sites/us) |
| New websites by registration month | Separate a registration cohort from its measurement month | [October 2026 registrations](https://trafficdig.com/new-sites/2026/10) |
| Competitor traffic analysis | Compare domain metrics and keyword overlap; use Pro MCP for related advertising accounts | [Research competitors](https://trafficdig.com) |
| SEO checker | Check your exported HTML locally with this repository's CLI | [TrafficDig](https://trafficdig.com) + the free checker below |
| Research guides | Published website research walkthroughs | [TrafficDig guides](https://trafficdig.com/en/guides) |
| MCP server for website traffic | Query six read-only tools from a compatible AI client with Pro | [Live MCP setup guide](https://trafficdig.com/en/mcp) |

Read the published [TrafficDig guides](https://trafficdig.com/en/guides) for website research workflows and the [MCP setup guide](https://trafficdig.com/en/mcp) to connect your AI client. The remote Pro MCP service is live. SEO checking here is a repository CLI capability, not a claim that TrafficDig offers a hosted SEO audit API.

## FAQ: competitor research and new websites

**Is TrafficDig a Similarweb alternative?** For developers exploring recorded website traffic, keywords and new websites, TrafficDig offers another research workflow. Coverage, measurements and available dimensions differ; this repository does not claim feature parity with Similarweb or expose Similarweb's API.

**How do I check website traffic without an MCP key?** Browse the [website](https://trafficdig.com) and its [new websites board](https://trafficdig.com/new-sites) under the website's access rules. Remote MCP requires Pro and a personal key; the local SEO checker is free.

**Can competitor traffic analysis prove a business is profitable?** No. Visits, growth and advertising/payment signals help form hypotheses; they do not establish revenue, profit or common ownership.

## Try the free checker

Python 3.10+; no dependencies, signup, token or installation required:

```sh
python3 cli/trafficdig-seo-check ./public
python3 cli/trafficdig-seo-check https://trafficdig.com --json
python3 -m unittest discover -s tests -v
```

Checks title/description length, headings, canonical, reciprocal hreflang, robots/noindex, sitemap availability and entry count, Open Graph/Twitter metadata, JSON-LD syntax, image alt attributes, internal links and optional llms.txt. Findings contain their source and suggested fix. Exit codes: 0 clean, 1 findings, 2 invalid invocation/target.

Directory mode reads local files only and checks local link targets. URL mode reads one page, direct language alternates and site auxiliary files; it does not crawl all internal links or execute JavaScript. Sitemap indexes are counted, not recursively fetched. Character lengths are heuristics; this is no ranking score or guarantee. Limits: 50 local HTML pages by default (`--max-pages`), 15 seconds per request (`--timeout`), 5 MiB per resource. Requests are read-only; URL mode contacts the requested sites, including alternate hosts declared by the page.

## Add the skill or Claude Code plugin

Use `skills/trafficdig/` in any client supporting Agent Skills. The short entry routes to traffic research, new-site discovery or SEO checks. [Skill guide](skills/trafficdig/docs/index.html).

For a local Claude Code installation from this checkout:

```text
/plugin marketplace add .
/plugin install trafficdig@trafficdig
```

The GitHub repository URL is reserved for `https://github.com/GoogleInside/trafficdig`; it has not been created or published by this task. Local checkout instructions work before publication. The plugin supplies `.mcp.json` and requests a sensitive `trafficdig_token` setting. Configure it in your client's protected settings; do not commit a real key. Hosts differ in userConfig support; if substitution is unavailable, configure the remote MCP connection directly using the client's credential storage. The free CLI works without enabling the authenticated plugin.

## Connect hosted MCP

Follow the published [TrafficDig MCP setup guide](https://trafficdig.com/en/mcp), sign in with Pro and use Account → MCP access to create a personal key. The account anchor is `/account#mcp`. For research walkthroughs, visit the [guides](https://trafficdig.com/en/guides).

Use Streamable HTTP with `https://trafficdig.com/mcp/<PERSONAL_KEY>`, or the bare `https://trafficdig.com/mcp` endpoint with an `Authorization: Bearer <PERSONAL_KEY>` header. These are endpoint templates, not public browsing links. Prefer protected headers where your client supports them; URL tokens can appear in logs. Never share or commit a personal key.

| Tool | Purpose |
|---|---|
| `search_sites` | Latest-board text, visits and advertising/payment signal filters |
| `get_site` | One domain's recorded traffic, growth, registration and keywords |
| `list_board` | Monthly traffic or growth ranking |
| `new_sites` | Websites by registration month |
| `related_sites` | Relationships through advertising accounts |
| `keyword_lookup` | Websites associated with a keyword |

[Exact parameters, result shape and limits](skills/trafficdig/references/traffic-research.md). Lists return at most 25 rows (default 10); unknown metrics remain null. Category filtering is currently unavailable. Shared advertising IDs do not establish ownership, and monetization signals do not establish revenue. Missing records do not mean zero traffic.

Pro is required for all MCP calls. Invalid/revoked/expired key: 401; non-Pro: 402; rate limit: 429 with Retry-After. Limits per key: 120 requests/hour and 1000/day UTC, including protocol requests. `server.json` is a prepared MCP Registry manifest, not a published registry listing. No personal token is included.

Example prompts: “Compare these two domains' latest recorded visits and keywords”; “Find 10 websites registered in a given month and explain their niches”; “Run a static SEO check on my exported HTML.”

## Contribute

Keep the CLI standard-library-only and read-only. Add local fixtures and unittest coverage for new behavior. Run the tests above before proposing a change. MIT license applies to this repository.
