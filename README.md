# AI API Toolkit

Three tiny, dependency-free tools for working with any **OpenAI-compatible** endpoint
(third-party relays, self-hosted gateways, official APIs):

| Tool | What it does |
|---|---|
| [`tools/api-check`](tools/api-check) | One command: list models → chat completion → streaming. Tells you if URL / key / model / SSE are all fine. |
| [`tools/sse-probe`](tools/sse-probe) | Measures inter-chunk timing of a streaming response, so you can tell "model is slow" from "a proxy is buffering SSE". |
| [`tools/error-lookup`](tools/error-lookup) | Offline lookup for 401/402/403/404/429/5xx: which layer failed, what to check first, whether retrying helps. |

No installation, no dependencies, no telemetry. Everything runs locally.

---

## Quick start

```bash
git clone https://github.com/<you>/ai-api-toolkit.git
cd ai-api-toolkit

# 1) validate an endpoint (bash, macOS/Linux)
./tools/api-check/check.sh https://your-endpoint.example/v1 sk-your-key your-model

# 2) validate it (PowerShell, Windows)
pwsh -File tools/api-check/check.ps1 -BaseUrl https://your-endpoint.example/v1 -ApiKey sk-your-key -Model your-model

# 3) find out why a stream stalls
python3 tools/sse-probe/sse_probe.py --base https://your-endpoint.example/v1 --key sk-your-key --model your-model

# 4) decode an error code
python3 tools/error-lookup/lookup.py 429
```

---

## `api-check`

```
$ ./check.sh https://example.com/v1 sk-xxx deepseek-flash
== 1/3 list models ==
HTTP 200
{"object":"list","data":[{"id":"deepseek-flash"} ...]}
== 2/3 chat completion ==
HTTP 200 {"choices":[{"message":{"content":"pong"}}]}
== 3/3 streaming ==
HTTP 200 data: {"choices":[{"delta":{"content":"pong"}}]}
```

| Result | Meaning |
|---|---|
| step 1 returns a model list | URL and key are correct |
| 401 | key missing / wrong / `Bearer` without a space |
| 404 | URL wrong — usually a duplicated `/v1` or a trailing slash |
| 429 | rate limited — back off, read `Retry-After` |
| step 3 stalls | something between you and the model buffers SSE |

## `sse-probe`

Prints the gap between the first and subsequent chunks. A healthy stream starts
fast and delivers tokens continuously; a buffered stream shows a long silent gap
or a single burst at the end.

```
$ python3 sse_probe.py --base ... --key sk-xxx --model deepseek-flash
first chunk after 0.42s
chunks: 42  median gap: 0.031s  p90: 0.088s  max: 0.310s
verdict: streaming looks healthy
```

## `error-lookup`

```
$ python3 lookup.py 403
403  layer: auth      retry: no
meaning: authenticated but not allowed
first:   read the message — model not enabled / IP not allowed / key disabled
```

Data lives in [`tools/error-lookup/error-codes.csv`](tools/error-lookup/error-codes.csv)
so you can edit or extend it.

---

## Links

- Docs & error-code handbook: <https://tcpojia.top>
- Error code guide: <https://tcpojia.top/posts/api-error-codes>
- base_url guide: <https://tcpojia.top/posts/base-url-guide>
- Client setup (Cherry Studio / Open WebUI / Cursor / CLI): <https://tcpojia.top/posts/client-setup-hub>

Contact: Telegram <https://t.me/tianci88666> · @tian1788888 · support@tianci888.xyz

## License

MIT — see [LICENSE](LICENSE).
