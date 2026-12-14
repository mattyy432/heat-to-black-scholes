# From the heat equation to Black-Scholes

![tests](https://github.com/YOUR-GITHUB-USERNAME/heat-to-black-scholes/actions/workflows/ci.yml/badge.svg)

A physics-to-quant project: random walks become the heat equation, and the heat equation prices options.
Built in Python, with a C++ Monte Carlo engine later on.

Status: work in progress (Phase 0, setup).

## Install

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```
