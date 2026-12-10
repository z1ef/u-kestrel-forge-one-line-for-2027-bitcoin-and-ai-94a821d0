#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to <output dir>/entry.txt (default /output, or $MAKEFUN_OUTPUT_DIR).

The line: dated to 31 December 2027, stakes one falsifiable threshold
(AI agents settling at least 1% of Bitcoin's on-chain volume in
agent-to-agent payments), and hedges it honestly ("a real niche, not the
economy") instead of hyping it. No network, no model call, no input read:
the output is fixed and deterministic, so every run writes identical bytes.

Line drafted 2026-12-10, when Bitcoin traded near $48,800 (CoinGecko);
the line itself makes no price call, so no price can go stale.
"""

import os
import stat

LINE = (
    "By 31 December 2027, AI agents will settle at least 1% of "
    "Bitcoin's on-chain volume in agent-to-agent payments \u2014 "
    "a real niche, not the economy."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # The gate counts characters (143), not bytes (145: the em dash is
    # 3 bytes in UTF-8), so assert on the string length.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    os.umask(0o022)
    main()
