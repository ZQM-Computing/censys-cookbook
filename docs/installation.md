# Installation and runtime prerequisites

## Offline pattern

The bundled Censys host-record fixture is reduced using Python's standard library. It does not require the Censys CLI, API key, network access, or a live host query:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Censys CLI

The README lists Censys CLI in historical fleet tooling but does not pin a release or dependency set. Follow the official [Censys CLI documentation and project](https://github.com/censys/censys-python), select an exact release and supported Python version, and install it in a dedicated virtual environment. Confirm the CLI name and version for the chosen release before writing automation; do not assume that the Python SDK and CLI interfaces are interchangeable.

Live queries require an owner-managed Censys API key. Store it in a secret manager or untracked local environment, never in source control or shell history. Use only authorized research scope and comply with provider terms. The offline fixture does not verify API access, query limits, or result freshness.

**Status: offline fixture runnable; Censys CLI package/version and live API behavior remain unverified.**
