# Deploying and Serving LLMs with vLLM

Running language models locally with [vLLM](https://docs.vllm.ai/) on Apple Silicon.

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended)
- vLLM with Metal support (`vllm` + `vllm-metal`)

## Setup

Install project dependencies:

```bash
uv sync
```

For local inference, activate your vLLM Metal environment:

```bash
source ~/.venv-vllm-metal/bin/activate  # or your vLLM venv
```

## Usage

### 1. Run a model in-process (`main.py`)

Loads the model directly in Python and generates text:

```bash
python main.py
```

Uses `Qwen/Qwen2.5-1.5B-Instruct` by default.

### 2. Serve a model and call it via API (`hosted-models.py`)

**Terminal 1 — start the server:**

```bash
vllm serve Qwen/Qwen2.5-1.5B-Instruct --gpu-memory-utilization 0.7
```

The server runs on port 8000 by default.

**Terminal 2 — run the client:**

```bash
python hosted-models.py
```

The client talks to the local OpenAI-compatible API at `http://localhost:8000/v1`.

## Project files

| File | Purpose |
|------|---------|
| `main.py` | Load a model with vLLM and generate text in-process |
| `hosted-models.py` | OpenAI client for a locally served vLLM model |

