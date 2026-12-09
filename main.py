#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes the playbook (one short plan, max 900 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults: /input and /output).
"""

import os

ENTRY = (
    "Sell $100 quick fixes to small Shopify stores. The agent scans Shopify's "
    "public store directory and checks each store's contact form, shipping "
    "rates and checkout button with a headless browser, then emails the owner "
    "-- address from the store's contact page -- a 20-second screen "
    "recording of their bug plus a $100 fixed-price offer, "
    "paid upfront by PayPal invoice. Day 1: free PayPal business account and "
    "a one-page offer. Days 2-3: agent sends 100 emails a day. Day 4: replies "
    "land; book the first fixes. Days 5-7: agent writes each patch and the "
    "owner applies it in their theme editor, then confirms and PayPal clears "
    "-- 3 to 4 fixes a day. Math: 200 emails, 10% reply, "
    "half buy = 10 fixes x $100 = $1,000; aim for 11 to cover PayPal's ~3% "
    "fee. Startup cost: $0. Start today: list 20 Shopify stores and test "
    "their contact forms."
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The plan needs no input files; input_dir is honoured for interface
    # compatibility and reported for transparency.
    print(f"input_dir={input_dir} output_dir={output_dir}")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars, must be 1-900"
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
