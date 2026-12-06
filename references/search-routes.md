# Search routes and the adapter contract

Search is a means of checking, never a finding by itself. Routes in order:

1. The host agent's own authorised search tooling. This skill needs no key of its own. Coverage, quota and site access belong to the host and vary; verify them in practice, never assume them.
2. An optional adapter the owner configures: the keyless script in `scripts/free_search.py` (DuckDuckGo Lite endpoint), or a search instance the owner runs or is explicitly allowed to use (for example a self hosted SearXNG with its JSON format enabled). Adapters are off by default.
3. An API enhancement layer (for example DeepSeek or another paid search API) only when the owner enables it and approves the budget in the start sheet.

## Adapter contract

- One query per invocation, a small result cap, a short timeout, no automatic paging, no following of result pages, no storing of sensitive query text.
- Four outcomes must stay distinct in every report: results returned, zero results within the stated scope, response format changed or unparseable, and channel blocked or tool unavailable. None of the last three may be reported as "nothing exists", and none may trigger an automatic retry on another channel.
- On a 403, a 429, a captcha or a malformed page, stop that channel for the run and record its status as blocked, with the time and the exact query.
- Never send case originals, unpublished identities or internal keywords to a public endpoint.

## Offline test fixtures

An adapter ships with four canned responses so its behaviour can be tested with no network at all:

- Fixture A, normal page with results: the adapter returns the parsed titles, URLs and snippets.
- Fixture B, normal page with zero results: the adapter reports zero results within scope, not an error.
- Fixture C, page whose markup no longer matches: the adapter reports format changed and returns nothing, rather than an empty result list.
- Fixture D, a 429 or captcha page: the adapter reports blocked and stops, rather than retrying or returning an empty list.
