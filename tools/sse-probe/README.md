# sse-probe

Measures the gap between streaming chunks so you can tell whether a stall comes
from the model or from something in the middle (nginx `proxy_buffering`, a CDN,
an API gateway).

```
python3 sse_probe.py --base https://endpoint/v1 --key sk-xxx --model name
first chunk after 0.42s
chunks: 42  median gap: 0.031s  p90: 0.088s  max: 0.310s
verdict: streaming looks healthy
```

Standard library only.

Docs: <https://tcpojia.top/posts/stream-cut-troubleshoot>
