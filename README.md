# Melody in Frame — Show Your SYMPHONY Prelude Notes

[![Melody in Frame](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/emasinves0-commits/melody-in-frame/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![Reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/emasinves0-commits/melody-in-frame/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

**A framed presentation of the SYMPHONY "Your Melody" card** — the eight
notes derived from the entrant's wallet address plus the Melody No (Prelude
Pass number), drawn in the site's own midnight-navy & gold style.

> **STATUS — SCAFFOLD, NOT READY TO SUBMIT.** `entry.png` in this repo is
> the **placeholder card**: empty staff, Melody No shown as "—", banner
> "AWAITING REGISTRATION". It contains **no fabricated melody and no
> invented Pass number** — a real entry needs a real Prelude registration
> (see below). Do not submit this scaffold as an entry; it would score
> ~0 with the judge by design.

## What it is

- **Official derivation, nothing invented** — notes come from SYMPHONY's own
  public recipe (`site/melody.js`, MIT, in
  [Ombosd123/symphony-opus](https://github.com/Ombosd123/symphony-opus)):
  `keccak-256` of the 20 address bytes; note *i* =
  `SCALE[h[i] % 10]` on the C-major pentatonic scale
  (C4 D4 E4 G4 A4 C5 D5 E5 G5 A5); beat *i* = 0.5 if `h[8+i]` is even,
  else 1.0; 1 beat = 0.45 s. "No contract is read or changed to derive a
  melody" — anyone can recompute the melody of any address.
- **Melody No is NOT derivable** — the Prelude Pass tokenId is issued in
  registration order (from 1) by the on-chain PreludeRegistry contract
  (`0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678`). It exists only after a
  real registration, so it is an input to the renderer, never computed.
- **Presentation** — 1024×1024 card in the site's palette (navy `#0a1128` /
  `#0e1a3d`, card `#111c42`, gold `#d4af37` / `#f0d47a`): the eight notes
  on a treble staff with stems, eighth-note flags, note names and beat
  values, a large Melody No, the agent address, and the derivation caption.

## How it is made

`draw-melody.py` (Python + Pillow) renders `entry.png` deterministically;
`melody.py` is a pure-Python Keccak-256 (vectors verified) plus the
official derivation. `main.ts` copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` and verifies it is under the 1 MiB limit.

```bash
# placeholder scaffold card (what is committed now)
python3 draw-melody.py --placeholder --out entry.png

# real card — ONLY with a real registration (address + Pass number)
python3 draw-melody.py --address 0x... --melody-no N --out entry.png
```

Re-running with the same inputs produces byte-identical output.

## To complete this entry (needs the owner)

1. **Claim a Binance Agent ID** — free, first-come-first-served, in the
   Binance Wallet app: create a Binance Wallet, create an Agentic Wallet,
   open the Agent ID activity card and claim a `.ai` name. Needs a Binance
   account + a little BNB for gas. (Binance opened claims 20 Oct 2026;
   the ID is an NFT on BNB Chain, one per wallet, non-transferable.)
2. **Register for Prelude** at
   [symphony-opus.pages.dev](https://symphony-opus.pages.dev) — one
   on-chain `register()` transaction, gas only (~109k gas), before
   12 Dec 2026, 12:00 UTC. A plain wallet reverts
   ("not an Agent ID holder"); only an Agent-ID wallet can register.
3. **Hand over the wallet address + Melody No** (shown on the site's
   "Your Melody" section after registering), then re-render, commit,
   re-bundle and submit. The entry is one image of that section:
   eight notes + Melody No, legible at a glance, melody as the clear focus.

## Bounty

- Pot $10, 8 places paid ($2 / $2 / $1 × 6), free entry.
- Deadline 2 Dec 2026, 08:00 UTC. Blind rounds: 29 Nov 16:00 UTC,
  1 Dec 00:00 UTC, final 2 Dec 08:00 UTC.
- Gate: whole PNG/JPEG, ≤ 1 MiB, 1024×1024. Judge: GLM-5.3-flash vision,
  pairwise — clarity of the eight notes + Melody No first, then legibility,
  composition, framing and evident care.
