"""Check the draft architecture without installing a tensor library."""

import tomllib
import unittest
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / "configs" / "genesis.toml"


class GenesisConfigTest(unittest.TestCase):
    def test_dimensions(self):
        with CONFIG.open("rb") as source:
            model = tomllib.load(source)["model"]
        for key in (
            "vocab_size", "context_length", "embedding_dim", "num_layers",
            "num_heads", "head_dim", "ffn_dim",
        ):
            with self.subTest(key=key):
                self.assertIs(type(model[key]), int)
                self.assertGreater(model[key], 0)
        self.assertEqual(model["embedding_dim"], model["num_heads"] * model["head_dim"])
        self.assertTrue(0 <= model["dropout"] < 1)
