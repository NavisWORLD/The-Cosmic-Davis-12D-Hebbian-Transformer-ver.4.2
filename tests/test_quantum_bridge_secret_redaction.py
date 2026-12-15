from pathlib import Path


def test_quantum_debug_logs_never_include_token_fragments():
    source = Path("cosmos/core/quantum_bridge.py").read_text(encoding="utf-8")
    assert "api_token[:" not in source
    assert "token (First 5)" not in source
    assert "Token configured: {bool(self.api_token)}" in source
