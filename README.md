# python-automation-toolkit

Plan repeatable automation runs from a completion ledger.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Import `pending` from app.py. `pending(["a", "b", "b"], {"a"})` returns `["b"]`. Record a key only after its work completes. A later run can retry unrecorded jobs in their original order.

## Limitations

Pure planning only. Use durable storage and transactional claims for concurrent workers. A crash between an external write and ledger update can cause a replay.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
