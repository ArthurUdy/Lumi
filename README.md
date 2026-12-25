# Lumi

Lumi is a learning project for building a small autoregressive language model in Python and PyTorch. The goal is to understand how a decoder-only Transformer learns to predict the next character, from preparing text and constructing training examples to evaluating generated output.

The first planned model, **Lumi v0.1 (Genesis)**, will use a character-level vocabulary, six Transformer blocks, eight attention heads and a context length of 256. Training will start from randomly initialized weights. The [initial configuration](configs/genesis.toml) is a design target. Parameter counts and evaluation results will be reported after implementation.

## Current status

The repository contains the project layout, a draft model configuration and a configuration check. The model, training loop and generation code are still to be implemented.

## Getting started

Python 3.13 is recommended for development. If you already have Python 3.12 or later, use that installation. The initial CPU check uses only the standard library.

```bash
git clone https://github.com/ArthurUdy/Lumi.git
cd Lumi
python3 --version
python3 -m unittest discover -s tests -v
```

Before installing third-party dependencies, create a virtual environment with the same interpreter. On Debian, install `python3-venv` if needed.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Repository guide

| Path | Purpose |
| --- | --- |
| `01_python/` through `06_transformer/` | Independent exercises in the [learning sequence](ROADMAP.md) |
| `lumi/` | Modules for tokenization, dataset construction, attention, model assembly, training and generation |
| `configs/` and `tests/` | Experiment settings and automated checks |
| `notebooks/` | Exploratory calculations and visualizations |
| `experiments/` and `evaluations/` | Reproducible experiment descriptions and evaluation reports |
| `growth_diary/` | Public technical milestones |
| `datasets/` and `checkpoints/` | Local storage for corpora and model state |

Keep raw datasets, checkpoints, local environments and private notes out of Git. For a reproducible run, record the code revision, configuration, dataset version, seed, device and evaluation procedure.
