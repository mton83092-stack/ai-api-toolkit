# error-lookup

Offline lookup for the error codes you actually hit with LLM APIs.

```
$ python3 lookup.py 403
403  layer: permission  retry: no
meaning: authenticated but not allowed
first:   read message: model disabled / IP restricted / key blocked
```

Edit `error-codes.csv` to extend it — it is a plain CSV.

Full handbook: <https://tcpojia.top/posts/api-error-codes>
