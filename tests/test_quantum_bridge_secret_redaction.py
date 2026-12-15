from pathlib import Path
import unittest


class QuantumBridgeSecretRedactionTests(unittest.TestCase):
    def test_debug_logs_never_include_token_fragments(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "cosmos" / "core" / "quantum_bridge.py").read_text(encoding="utf-8")
        self.assertNotIn("api_token[:", source)
        self.assertNotIn("token (First 5)", source)
        self.assertIn("Token configured: {bool(self.api_token)}", source)


if __name__ == "__main__":
    unittest.main()
