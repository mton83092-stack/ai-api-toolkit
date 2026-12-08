#!/usr/bin/env python3
"""Measure SSE chunk timing for an OpenAI-compatible chat endpoint.

Distinguishes "model is slow" from "a proxy buffers the stream".

Usage:
  python3 sse_probe.py --base https://host/v1 --key sk-xxx --model name
"""
import argparse, json, statistics, sys, time, urllib.request


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--prompt", default="count from 1 to 30")
    ap.add_argument("--max-tokens", type=int, default=128)
    a = ap.parse_args()

    url = a.base.rstrip("/") + "/chat/completions"
    body = json.dumps({
        "model": a.model,
        "max_tokens": a.max_tokens,
        "stream": True,
        "messages": [{"role": "user", "content": a.prompt}],
    }).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Authorization": "Bearer " + a.key,
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
    })

    t0 = time.time()
    gaps, first = [], None
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            for raw in r:
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                payload = line[5:].strip()
                if payload == "[DONE]":
                    break
                now = time.time()
                if first is None:
                    first = now - t0
                else:
                    gaps.append(now - t0)
    except Exception as e:
        print("request failed:", e)
        return 1

    if first is None:
        print("no chunks received")
        return 1

    deltas = [gaps[i] - (gaps[i - 1] if i else 0) for i in range(len(gaps))]
    if not deltas:
        print(f"first chunk after {first:.2f}s, only one chunk -> possible buffering")
        return 0

    d = deltas[1:] if len(deltas) > 1 else deltas
    med = statistics.median(d)
    p90 = sorted(d)[int(len(d) * 0.9) - 1] if len(d) > 2 else max(d)
    print(f"first chunk after {first:.2f}s")
    print(f"chunks: {len(deltas) + 1}  median gap: {med:.3f}s  p90: {p90:.3f}s  max: {max(d):.3f}s")

    if first > 3:
        print("verdict: slow first token (queue or cold start)")
    elif max(d) > 2.0:
        print("verdict: long silent gap -> likely buffered by a proxy/CDN")
    else:
        print("verdict: streaming looks healthy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
