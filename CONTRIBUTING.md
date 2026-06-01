# Contributing

Thanks for considering a contribution.

## Development setup

```bash
git clone https://github.com/Colors9527/ctxpack.git
cd ctxpack
python -m venv .venv
source .venv/bin/activate
python -m pip install -e . pytest
pytest
```

## Good first changes

- Add more secret redaction patterns.
- Add tests for ignore patterns.
- Improve Windows compatibility.
- Add examples for common frameworks.

## Pull request checklist

- Keep the CLI small and dependency-free unless there is a strong reason.
- Add tests for behavior changes.
- Update the README when changing user-facing behavior.
