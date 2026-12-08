# api-check

Validate any OpenAI-compatible endpoint in three steps.

```
./check.sh https://endpoint/v1 sk-xxx model-name
pwsh -File check.ps1 -BaseUrl https://endpoint/v1 -ApiKey sk-xxx -Model model-name
```

Step 1 tells you if URL and key are right, step 2 if the model works,
step 3 if streaming is actually streaming (and not being buffered).

Docs: <https://tcpojia.top/posts/api-error-codes>
