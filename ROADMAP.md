# Learning sequence

Each stage ends with a small result that can be checked independently. The numbered directories are for exercises. Reusable implementations belong in `lumi/`.

| Stage | Exercise | Check |
| --- | --- | --- |
| [01 Python](01_python/) | Count characters and build a vocabulary | Check empty input, punctuation and repeated characters by hand. |
| [02 Mathematics](02_mathematics/) | Work through dot products, shapes and derivatives | Predict the result on paper and verify it with small arrays. |
| [03 Neural networks](03_neural_network/) | Train a neuron and a small multilayer network | Compare hand-computed gradients with automatic differentiation. |
| [04 Language modeling](04_language_model/) | Build a bigram baseline and a character tokenizer | Check round trips, unknown characters, shifted targets and held-out loss. |
| [05 Attention](05_attention/) | Implement causal self-attention | Changing future tokens must leave earlier outputs unchanged in evaluation mode. |
| [06 Transformer](06_transformer/) | Assemble a decoder block and stack multiple blocks | Check output shapes, parameter sharing and gradients on a tiny batch. |

## First training run

1. Document corpus provenance and usage rights. Keep validation data separate.
2. Derive the vocabulary from training data and update the draft configuration.
3. Verify that a tiny model can overfit a small batch on CPU.
4. Save the initial state before the first update. Test checkpoint restoration on a short run.
5. Train on the selected device, record training and validation losses, and compare samples under fixed prompts and seeds.

Use a GPU for device checks, throughput measurements and larger runs as needed. Keep small correctness tests runnable on CPU.
