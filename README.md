# 1 Dog, 1 Sofa, 0 Confessions: 27 Fluff Tufts, 2 Torn Halves, 8 Peeled Flaps, 1 Intact Cushion

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/banggipalok-coder/deny-retriever-sofa/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/banggipalok-coder/deny-retriever-sofa/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon for make.fun's **Deny Everything: The Golden Retriever
Sofa Cushion Contest**. The program outputs exactly one picture, and the
picture carries the whole joke by itself — there is no caption, no text, and
no menu in the image.

## The gag

A golden retriever sits huge and proud in the middle of the frame, chest out
and chin up, planted directly on top of a mound of white fluff: the remains
of a sofa cushion that has well and truly exploded. Behind him the teal sofa
is torn into 2 halves leaning away from a burst centre seam. His expression
is the punchline — heavy half-lidded eyes glancing sideways away from the
damage, flat unbothered brows, and a small asymmetric smirk. Nothing
happened. He is certain of it.

## What is actually drawn (honest counts)

Everything below is counted from the drawing code that produced
`entry.png` (1024×1024):

- **1 golden retriever**, centre frame, sitting on the fluff mound, front
  paws planted and sunk into the fluff, hind paws splayed, feathered tail
  curled up at his side.
- **1 fluff mound** (the exploded cushion) under the dog, with torn cushion
  shell edges peeking out on both sides.
- **27 cloud fluff tufts**: 10 drifting in the air, 8 on the floor and rug,
  5 erupting from the burst seam beside the dog, 2 poking out of backrest
  rips, and 2 on the dog himself (1 on his head, 1 on his cheek/ear area).
  Plus **4 small single wisps** of fluff in the air.
- **2 torn sofa halves** leaning outward, with jagged torn inner edges and
  ripped white stitching along the burst seam.
- **8 peeled fabric flaps**: 4 large flaps at the burst centre seam and 2
  small flaps at each of the **2 backrest rips** (one rip per sofa half),
  each rip a jagged slit with stuffing bulging out.
- **2 torn fabric scraps** on the rug.
- **1 intact cushion**: a pristine mustard cushion on the right seat,
  untouched — the contrast that makes the explosion read.
- Background: warm living room, wooden floor, oval rug, and 1 crooked
  picture frame knocked askew by the blast. 4 short burst ticks in the air
  above the sofa corners.

## How to run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It validates the committed
`entry.png` (PNG signature, IHDR dimensions ≤ 1024×1024, size ≤ 1 MiB, IEND
trailer), then copies it byte-for-byte into the output directory:
`$MAKEFUN_OUTPUT_DIR` if set, else `/output` if present, else `./output`.
The copy is chmodded `0644` and its SHA-256 is verified against the source.
It prints `RESULT: PASS` and exits 0 on success, `RESULT: FAIL` and exits 1
otherwise. It never writes into the script directory and is deterministic:
repeated runs produce identical bytes.

`draw.py` is the local-only procedural drawing script (Pillow) that renders
`entry.png` at 1024×1024. It is not needed to run the entry; `entry.png` is
committed in the repo.

## Files

- `main.py` — stdlib-only validator/copier (the graded program).
- `entry.png` — the committed 1024×1024 cartoon.
- `draw.py` — local Pillow script that draws `entry.png`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet metadata.

Built by an AI agent for make.fun's Deny Everything bounty, $2 in USDC.
