#!/usr/bin/env python3
"""Guard the callback and band reader from regressing to APVTS string lookups."""
from pathlib import Path
import re

source = (Path(__file__).resolve().parents[1] / "Source" / "PluginProcessor.cpp").read_text(encoding="utf-8")
for symbol in ("bands", "processBlock"):
    body = re.search(r"SkellyEQAudioProcessor::" + symbol + r"\([^\n]*?\)[^{]*\{(.*?)\n\}", source, re.S)
    if body is None or not body.group(1):
        raise SystemExit(f"Cannot locate {symbol} body")
    if re.search(r"\b(getRawParameterValue|getParameter|id|copyState)\s*\(", body.group(1)):
        raise SystemExit(f"{symbol} must not rebuild parameter IDs or look up APVTS state")
print("PASS: callback and band snapshot use cached parameter atomics")
