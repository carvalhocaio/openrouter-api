# OpenRouter API in Python

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![OpenRouter](https://img.shields.io/badge/OpenRouter-Unified%20LLM%20API-6467F2)](https://openrouter.ai/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)

A compact learning project inspired by the Real Python tutorial on OpenRouter.

This repository is meant to learn and demonstrate how to use OpenRouter's unified API in Python to work with multiple LLM providers.

## Table of Contents

- [Project goal](#project-goal)
- [Project structure](#project-structure)
- [Dependencies](#dependencies)
- [Quick start](#quick-start)
- [Reference](#reference)

## Project goal

The examples focus on:

- authenticating with an OpenRouter API key
- listing available models
- sending prompts with automatic model routing
- sending prompts to a specific model
- routing requests with provider preferences (price-aware)
- using fallback models for reliability

## Project structure

| Script | Description |
| --- | --- |
| `get_models.py` | Lists models available to your API key. |
| `ask_auto_model.py` | Sends a prompt using `openrouter/auto`. |
| `ask_specific_model.py` | Sends a prompt to a specific model. |
| `route_requests.py` | Demonstrates provider routing configuration. |
| `fallback_models.py` | Demonstrates model fallback behavior. |

## Dependencies

- Python 3.10+
- `requests`
- `python-decouple`
- OpenRouter API key (`OPENROUTER_API_KEY`)

Dependencies are declared in `pyproject.toml`.

## Quick start

```bash
# install dependencies
uv sync

# create environment file
printf "OPENROUTER_API_KEY=your_openrouter_api_key_here\n" > .env

# run examples
uv run python get_models.py
uv run python ask_auto_model.py
uv run python ask_specific_model.py
uv run python route_requests.py
uv run python fallback_models.py
```

If you prefer `pip`, create a virtual environment and install `requests` and `python-decouple` manually.

## Reference

- Real Python: [How to Use the OpenRouter API to Access Multiple AI Models via Python](https://realpython.com/openrouter-api/)
