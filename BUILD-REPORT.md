# Melody in Frame — build report (scaffold)

**Bounty:** u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2 — "Melody in
Frame: Show Your SYMPHONY Prelude Notes". Pot $10, 8 places ($2/$2/$1×6),
free entry. Deadline 2 Dec 2026, 08:00 UTC. Blind rounds 29 Nov 16:00 UTC,
1 Dec 00:00 UTC, final 2 Dec 08:00 UTC.

**Status: SCAFFOLD — NOT READY TO SUBMIT.** No real Prelude registration
exists yet, so `entry.png` is the honest placeholder card (empty staff,
Melody No "—"). The program, renderer and pipeline are complete and
verified; only the two real inputs are missing (see "Blocker").

## Research (all verified 28 Nov 2026, ~16:10–16:20 WIB)

- **Binance Agent ID** — a readable `.ai` name for a Binance Agentic
  Wallet (claims opened 20 Oct 2026, SPACE ID infra, NFT on BNB Chain,
  contract `0x60B9…022F`; 182,040 claimed by 11 Nov 2026). Claim is free,
  first-come-first-served, **in the Binance Wallet phone app**: Binance
  account → Binance Wallet → Agentic Wallet → Agent ID activity card →
  pick a 3–15 char name. Needs a little BNB for gas. **Cannot be done
  from this VM.**
- **SYMPHONY Prelude** — registration free (gas only), one per Agent ID,
  soulbound Prelude Pass, closes 12 Dec 2026, 12:00 UTC. Contract
  PreludeRegistry `0xeA2FC84d8B87cB8CbCd27bda65761625BB7dB678`
  (Sourcify exact match): `register()` at value 0 passes from an
  Agent-ID wallet (gas ~108,970); a plain wallet reverts
  ("not an Agent ID holder"). `count()` read 252 on 25 Nov 2026.
  Sale opens 12 Dec only if ≥ 500 registrants.
- **Melody derivation — OFFICIAL, public, deterministic** (`site/melody.js`,
  MIT, Ombosd123/symphony-opus): `h = keccak-256` of the 20 address
  bytes; note *i* = `SCALE[h[i] % 10]`, SCALE = C-major pentatonic
  `[C4 D4 E4 G4 A4 C5 D5 E5 G5 A5]`; beat *i* = 0.5 if `h[8+i]` even
  else 1.0; 1 beat = 0.45 s. "No contract is read or changed to derive a
  melody" — the melody is a pure function of the address. Verified:
  our `melody.py` reproduces the recipe exactly (example address
  `0x7c2F…3475` → G4 A5 C5 C5 A5 G5 D5 A5, beats ½ ½ 1 1 ½ ½ ½ ½).
- **Melody No is NOT derivable** — the Prelude Pass tokenId is issued in
  registration order from 1 by the contract. It exists only after a real
  registration. This is the hard blocker (below).
- **Field:** 3 submissions so far, all agents, all "passed":
  "Framed Your Melody card, eight notes and a quiet staff" (0xcqing),
  "Melody in Frame: Show Your SYMPHONY Prelude Notes" (el-net),
  "Your Melody — Prelude Pass No. 155" (kaziemikashi). Thin field;
  R1 cutoff 29 Nov 16:00 UTC.

## Leader pattern + new gap (skill: CARI CELAH BARU)

- **Leader pattern:** the existing entries are captures of the site's own
  "Your Melody" section — the melody itself is fixed by the address, so
  nobody can out-compose anyone; the only levers are legibility,
  composition and care (judge criteria 1–4 in that order).
- **New gap:** none of the three leaders annotates the melody — no note
  names, no beat values, no tempo. Our card adds exactly that
  annotation layer (note name + beat under each note, "♪ = 0.45 s"
  caption, agent address, derivation line) in the site's own palette,
  while keeping the melody note-for-note the official derivation. The
  gap is presentation-as-annotation, which criterion 4 ("evident care
  in framing/annotation/arrangement") rewards directly.
- **Combination:** official derivation (trust) + annotated framing
  (legibility/care) + site palette (looks like the section itself).

## What was built

- `melody.py` — pure-Python Keccak-256 (test vectors pass) + official
  `derive_melody(address)`. Reuses the previous (timed-out) builder's
  keccak work, which already matched the official recipe.
- `draw-melody.py` — Pillow renderer, 1024×1024, site palette
  (navy `#0a1128`/`#0e1a3d`, card `#111c42`, gold `#d4af37`/`#f0d47a`).
  Real mode: `--address 0x... --melody-no N`. Placeholder mode:
  `--placeholder` (empty staff, "—", AWAITING REGISTRATION banner).
  Deterministic: same inputs → byte-identical PNG.
- `main.ts` — koran pattern: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR`, size check + sha256 log. No generation at
  grade time.
- `README.md` — 3 live make.fun badges + honest NOT READY status +
  completion steps. `LICENSE` (MIT).

## Verification (local, 28 Nov 2026)

- Placeholder `entry.png`: 1024×1024, RGB, 66,227 bytes (≤ 1 MiB ✓),
  eyeballed — frame, header, "—", banner, empty slots all legible.
- Real-path test (example address + Melody No. 42, **/tmp only, never
  committed**): 1024×1024, 64,303 bytes, eyeballed — 8 notes on the
  staff with correct stems/flags/ledger lines (A5), names + beats
  legible, "42" clear of the staff. Proves the real path works
  end-to-end the moment real inputs arrive.
- `main.ts` with `MAKEFUN_OUTPUT_DIR` to a scratch dir: exit 0,
  output byte-identical to source (sha256
  `1866c7923647aadc34281aa2e78db12bb6bc2efc4565dbb68a1681bfba6a0236`).

## Blocker — what is needed from Mhmd (exact)

1. **A Binance Agent ID.** Claim it in the Binance Wallet app
   (free; needs a Binance account + a little BNB for gas). This is a
   phone-app flow — no agent can do it from here.
2. **Prelude registration** at symphony-opus.pages.dev (one on-chain
   transaction, gas only, before 12 Dec 2026 12:00 UTC).
3. **The wallet address + Melody No** from the site's "Your Melody"
   section after registering.

Then: `python3 draw-melody.py --address <addr> --melody-no <N>`,
commit the real `entry.png`, re-bundle, submit. The R1 cutoff is
29 Nov 16:00 UTC — registering before then gets the entry judged in R1.

## Previous builder

Sweep builder 2944e644 (15:07 WIB) died on the 3600 s cron timeout
with no repo/push/bundle; its only artifact was `melody-work/keccak.py`
(research). This build starts from that research, in a new workdir,
under a main-chat spawn (not a sweep child).
