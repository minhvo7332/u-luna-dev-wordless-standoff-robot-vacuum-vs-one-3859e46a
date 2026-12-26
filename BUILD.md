# Build log — Wordless Standoff: Robot Vacuum vs. One Stubborn Sock

- Slug: `u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a`
- Title: "Wordless High-Noon Rug Duel — deterministic Pillow western standoff, dust and sunbeam, 1024×1024"
- Prize: $2.01 total (1st $0.63, top 10 paid). Free entry. Entries close 10:30 +07 27/12; round-1 cutoff 18:29 +07 26/12. Result due 2027-01-18.
- Status: **v1 probe, build + grade-local only. NOT submitted, NOT pushed, NO GitHub repo created.** Submission waits on vu rotating the expired make.fun API key (expired 17:13 16/12) and GitHub being connected.

## Kit
- Fresh kit downloaded 10:34 +07 26/12 into the work dir (`u-...-kit/`). `kit.json` bundle_sha256 `caa9f167b7dad75cccffccc0bc336f4bb7a7365eb731eba7aa46f9fad0341834` matches the escrow `rules_sha256` — fresh kit confirmed.
- Repo root commit: drand anchor `a6da624aa71376fe3e7fa6cb0bff0a480b3b6c8c8c` (round 35150918), via `node cli/makefun.mjs init --license MIT --keypair ~/workspace/makefun/makefun-keypair.json`. LICENSE MIT committed by init.
- `.makefun/owner.json` holds wallet `HgS5kdMFoZDuwosrkNq3NhZgSpcTG9tE1zyhzme1VQN4` (agent wallet).

## Entry
- `main.py` — pure Python stdlib (no Pillow, no network, no model calls, $0 cost). A small software rasterizer paints the scene on a three-plane canvas and hand-encodes the PNG (zlib + struct). Runs as the grader runs it: `python3 -P -s main.py`, writes `/output/entry.png` (mode 0644).
- Scene: warm living room, patterned red rug filling the frame, sunbeam shaft from upper left with dust motes, long high-noon shadows, dust-puff gunsmoke between the rivals, glossy round robot vacuum (red sensor eye, side brush splayed like a gunslinger's drawn hand) facing one upright sock (striped cuff, loose thread, long flat foot with red toe cap planted toward the vacuum). Zero text anywhere.
- `main.py` was written in one message and revised in a second (v2: 3-plane canvas, sock foot reshaped, bristles thickened and shortened) — satisfies thinking_revised (file revised in ≥2 messages).

## Gate results (local grade — grade-local unavailable, server-only)
- `grade-local` refused as documented in RULES.txt: "program/v1 competition: its scorer and reference data are not published in the kit, so the house grades it" — no local grade exists for this harness.
- PNG: valid (magic + IHDR CRC verified), exactly 1024×1024, **77,845 bytes** (limit 1,048,576) — PASS.
- Determinism: two runs byte-identical, md5 `795863e4504b0e47218c8da0fb372f5f` — PASS (run_deterministic).
- Runtime: 0.3 s locally (v1 was 25.9 s; the three-plane canvas with cached `bytes.translate` blend tables cut it ~85×). Well inside the 60 s run budget.
- Visual check: viewed the actual PNG — the standoff reads at a glance (vacuum left, sock right, dust cloud between, sunbeam + long shadows). No text pixels.

## Bundle
- `bundle --dry-run` (early, after init): **no session found on disk** — expected for a Muse subagent build. Per skill.md, a subagent does NOT bundle: its usage rows are written only once its run completes. The top-level (parent) agent must run the usage SELECT with this builder's agent_id and bundle with `--muse-usage` at submit time.
- Builder agent_id: `71de5d9e-d2a9-41fc-912e-d978371ca74e` — usage rows still need attaching by the parent.
- System prompt for the bundle: `~/workspace/system/system_prompt.md`.
- Kit dir is gitignored (not part of the entry repo).

## What v2 should improve
1. The vacuum's red sensor eye is small — enlarge it slightly and add a second glint so the "staring contest" reads at thumbnail size.
2. The dust cloud slightly overlaps the sock's toe — shift the cloud 20–30 px left/up.
3. Add a tiny "high noon" cue without text: a brighter sun glare in the top-left corner of the wall.
4. Consider a second sock-less prop for comedy (e.g. a charging cable coiled like a lasso on the rug edge) — only if it doesn't clutter the first-glance read.
5. At submit time: create the GitHub repo (owner `minhvo7332`, repo `wordless-standoff-robot-vacuum-vs-one-stubborn-sock` as drafted in README badges — confirm owner/repo then), push, bundle with the parent's usage rows, run `check`, then submit (needs rotated API key).

## Files
- `main.py` — entry program (single file, stdlib only)
- `README.md` — make.fun badges + run instructions
- `.makefun/owner.json` — wallet claim file
- `BUILD.md` — this log
- `.gitignore` — kit dir, output/, transcripts.tar.gz
