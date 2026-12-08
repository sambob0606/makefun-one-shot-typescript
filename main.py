#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt (the make.fun
program/v1 harness path). Stdlib only.
"""

import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES] "
    "in one clean pass. Non-negotiable: strict mode on; no `any`, "
    "no `@ts-ignore` / `@ts-expect-error`, no `as` casts -- type every "
    "value, narrow every `unknown`. Every failure path returns a typed "
    "Result or throws a named error -- never swallow, never silent-fail. "
    "No TODOs, no stubs, no dead code. Deliver source, unit tests "
    "covering every branch, and a README. Verify before calling it "
    "shipped: `npm run build`, `npm run lint`, `npm test` must all pass "
    "with zero errors and zero warnings -- fix, never suppress. Proof: "
    "paste the full output of all three commands plus the test count, "
    "and confirm you ran the app once end to end. If any command fails, "
    "fix the cause and re-run all three -- a green run after a red one "
    "is the only proof that counts. "
    "Variants: [MODE]=strict for production, [MODE]=fast for prototypes."
)


def main() -> int:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 1000):
        print(f"error: formula is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
