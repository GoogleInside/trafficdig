# Website traffic and competitor research

Use the live authenticated TrafficDig MCP tools. Follow https://trafficdig.com/en/mcp (中文：https://trafficdig.com/zh/mcp) for setup and https://trafficdig.com/en/guides (中文：https://trafficdig.com/zh/guides) for research walkthroughs. Require Pro and a personal key created at https://trafficdig.com/account#mcp. Never ask users to paste keys into chat or commit them.

1. Call `get_site` with a bare `domain` for each competitor.
2. Use `search_sites` to find alternatives, then inspect selected domains.
3. Use `keyword_lookup` for a keyword; use `related_sites` for advertising-account relationships.
4. Report returned month, visits, growth, keywords and source links. Preserve null/unknown values and “not recorded”. Separate observations from hypotheses.

## Actual tool contract

All list limits are integers 1–25, default 10. Unknown fields are rejected (legacy `ask` is ignored).

| Tool | Arguments | Returned data inside JSON text content |
|---|---|---|
| search_sites | query (max 200, default empty), min_visits/max_visits (nonnegative), has_ads/has_payment (boolean), category (max 80), limit | month, rows, public_only; category is unavailable and supplying it gives no matches |
| get_site | domain (bare DNS hostname, max 253) | rows with visits, data_month, growth, registered, keywords (up to 10 keyword/volume pairs), advertising_accounts, ad/payment signals, link |
| list_board | period (YYYY-MM, latest by default), sort (visits or growth), limit | month, rows, public_only |
| new_sites | month (registration YYYY-MM, latest by default), limit | month, data_month, rows with registered, public_only |
| related_sites | exactly one of domain or pub_id (pub- plus 16 digits), limit | rows, shared, public_only; shared ad accounts are not expanded |
| keyword_lookup | keyword (normalized 2–60 characters), limit | month, total, rows with keywords, public_only |

Summary rows contain domain, visits, growth, category (currently null), has_ads, has_payment and link where available. Results may instead include an empty rows array and message. Tool output is `content: [{type: "text", text: "<JSON>"}]`; responses are byte-bounded and can set `truncated: true`. A limit is a cap, not a promise of that many rows. Search uses the latest traffic board, not an exhaustive database search. The MCP does not implement a revenue sort.

## Connection and errors

Stateless Streamable HTTP: POST https://trafficdig.com/mcp/<PERSONAL_KEY>, or POST https://trafficdig.com/mcp with `Authorization: Bearer <PERSONAL_KEY>`. An explicit Authorization header takes precedence over the URL key. Use a client credential store; URL keys can leak in logs.

Invalid, revoked or expired keys: HTTP 401. Valid key without Pro: 402. Per-key limits: 120 requests/hour and 1000/day UTC; 429 includes Retry-After. Protocol requests also consume quota. Do not retry 401/402 automatically. Respect Retry-After. No anonymous trial endpoint exists. GET event streams are not offered. The published public setup pages are /en/mcp and /zh/mcp; use the unprefixed /mcp endpoint for authenticated protocol requests.
