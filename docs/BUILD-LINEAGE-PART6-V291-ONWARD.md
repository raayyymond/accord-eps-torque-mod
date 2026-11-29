# BUILD LINEAGE — Part 6: the per-build entries from V293 onward

🛑 **This is a CONTINUATION of [`docs/BUILD-LINEAGE.md`](BUILD-LINEAGE.md), which is the ENTRY POINT.**
Split out at the 2026-09-13 close-out, when the entry file crossed **233 KB** against the 256 KB `Read`
cap (past it a file loads with its tail **silently truncated and no warning**). The RULES, the struck
levers, the ledger corrections, **Part 2 (code caves / GATE 1 / GATE 2)**, Part 3 and Part 4 all stay in
the entry file and are **not** repeated here.

⚠ **This file is `PART6`, not `PART5`.** `docs/BUILD-LINEAGE-PART5-V122-ONWARD-MEASURED.md` already
exists and is a different artifact — a generated V122 → V210 address index with no reasoning in it. The
two must never be confused.

**V291 and V292 keep their entries in the entry file** (V292's with its FLEW verdict). **V293 has a
one-line stub there so `grep V293` lands**, and its full entry is below. Every later build's entry goes
here.

🛑 **Same rule as everywhere else: grep by ADDRESS across BOTH files plus
[`BUILD-LINEAGE-PART1-LEVER-INDEX.md`](BUILD-LINEAGE-PART1-LEVER-INDEX.md) before proposing any
calibration edit, and state the cell's on-car result. FALSIFIED ≠ INERT-BY-MODE ≠ never-tried.**

---

### V293 — TORQUE MODE: the LKAS rate feedback clamped to zero, D killed twice over, the forward path re-levelled  (2026-09-13, **✈ FLEW 2026-09-13 on route `75604b0a432fdc89_00000070--717f5a7866` — see the FLIGHT paragraph right below this heading. Pre-flight status: CLEARED AS THE FLIGHT CANDIDATE OVER ONE DISSENT (B2 as written). A/C/D PASS; B1, B3, B4, B5, B7 PASS, B8 reported; B2 and B6 FAIL AS WRITTEN and both are adjudicated. V282 is the fallback; the fork preset is MANDATORY; the first drive is an IDENTIFICATION drive; the low-speed 1–4 Hz signature is the first revert trigger. The decision to fly is the operator's. Nothing is flashed.**)

> ✈ **FLEW 2026-09-13, route 70 (19 segments, 858 s laterally engaged, fork `Dom` `4247cb09e`, rev-1 toggle
> config confirmed in `initData` and by the 100 Hz Kp read 0.3000). THE OPERATOR'S SCORE, verbatim:** *"I did not
> experience any classic grinding or stuttering."* / *"steering felt ratchety, like the wheel did not move smoothly
> but only snapped between angles rather than smoothly moving between them"* / *"Sometimes steering felt loose and
> then sometimes there was oversteer and other times on hard transients, it would overshoot then correct slightly."*
> **Bands (the instrument, `V293-FLIGHT-READ-r70-2026-09-13.txt`):** the edit-live identity HOLDS (|427 tap| vs the
> image surface R² 0.986, resid 22 counts, sign(T) = +sign(cmd)) — the EPS rate loop is dead on the wire; 18–22 Hz
> ring present in **1.1 %** of windows (9.8–20.9 % on every reference), present-window amplitude ×0.43 of V282's
> (gate ≤ 0.40 — a marginal miss of its own clause, not a null: the terminal null sentence's antecedent "unchanged"
> is NOT met, so the in-loop class is NOT closed by this drive; the drive-controlled 18–22 Hz reads 1.88 = ×0.55 of
> r6c, and the excess moved DOWN to 9–17 Hz, unexplained); F7 strong-turn ripple **0.00**/100 s; 6–8.5 Hz tap ripple
> ×0.10; 5–9 Hz ×1.6–1.9 broadband (predicted); 13–17 Hz ×1.03; a 10.55 Hz +3.8 dB line not gated. **One REVERT
> trigger fired — the OUTER LOOP:** a genuine 1.2–1.8 Hz peak in command and angle (angle 3.55° at 0–5 m/s, 2.5×
> the worst reference; 6.5–11.8 dB prominence below 20 m/s where no reference has any), which the pre-registration
> assigns to the FORK TUNE, not the firmware. **The plant left behind is a SPRING + Coulomb friction, not a rate
> servo** (`V293-PLANT-IDENT-2026-09-13.md`): torque per degree 0.0079/0.0113/0.0154 u at 12.5/18.5/28.5 m/s, soft
> below 8; F 0.010–0.012 u; the fork's model was wrong twice (no friction, one LAF at all speeds — measured 3.2 → 6.4
> with speed, ×2.8 with amplitude); the ratchet is MEASURED (dwell-then-jump 6–39× V282 at th 0.25, the command 3×
> smoother); the low-speed loop had PM −11° from the hard-coded low-speed factor. **Authority vs stock, re-verified
> from the three images:** peak ×6.17 (2461 vs 399 lane counts), every authority cell exactly ×6.000, median ×4.35 —
> nothing changed. **Disposition: V293 STAYS IN THE CAR; the fix is the FORK — plant tables re-identified in code
> (Dom `66cf4454a`) + the rev-2 toggle config (`toggle-config_V293_torque_mode_r2.json`: plant FF on, friction 0.011,
> LAF 14, Kp 0.85, Ki 0.30, offset off).** Handoff `HANDOFF-2026-09-13-v293-flew-plant-is-a-spring.md`.

**Class — V279 rev 2's STRUCTURE (2026-09-02, built, never flown) REBASED ONTO V282: the LKAS lane stops
being a rate regulator and becomes a linear TORQUE MAP, `T = f(cmd)·taper`, with no rate feedback and no
derivative term.** It is **not a new lever** — V279 built the same three mechanisms on a V268 base. What
is new is **(i) the base** (V282's ×6 map, its clamps, its 0x14A cave and its `0x1AB` torque tap all come
along), **(ii) the r24 dose**, and **(iii) the StarPilot preset that flies it.** Against the recent arc:
V288 worked the **reference** side (setpoint pre-filter) and was null on the grinding; V289 put a **notch
on the loop output** and the ring relocated; V291/V292 **lowered the loop's feedback bandwidth** and the
ring did not fall while the 7 Hz mode came back. **V293 removes the loop instead of shaping it** — the
first build since V279 to change *what the loop is* rather than *how it is tuned*, and the first ever to
do so on a base the operator has driven and accepted.

**base** V282 (`_v282_…FEEDBACK46080.TORQUE.TAP_plain_image.bin`) · **CAL-ONLY, not one code byte** ·
**image** `f75e77cf0ba9d93b5302196877e59c6a41deae4983afc09ade99c5b766e1db17` · **rwd**
`ac4723865378ff376086174bbb82fcabf07c435fae5bf5706a6ef83caa6e71ba`
(`39990-TVA,A160-V293-V282BASE-TORQUEMODE.FB0-KD0.BANK.ALL+DCLAMP0-KP.FLAT.120.ALL-R24.2048-MAP.LINEAR.TO6X.TORQUE.TAP-0x13000-0x100000.rwd`,
**exactly one V293 rwd on disk**) · **242 assertions** (census **64 substantive / 172 vacuous / 6
tautological** post-`scriptfix`; 63/172/6 at write time, and adversary C found the substantive count
**overstated by 23**) · **16/16 mutations caught** (13/13 at write time) · **378 diff bytes over 6 CRC blocks, ZERO of them below `0xC0000`** — the cal-only claim is a
byte fact, not a docstring claim · script
`analysis-2020accord/builds/v108_plus/build_v293_tva.py` (agent `builder293`; presets + `--grid`, a
zero-edit control, `KP_SCOPE = all`), sha256 **`8ffb29a9…` at write time**; agent `scriptfix` then applied
adversary C's four hygiene fixes (the docstring's 87 % → 14.5 %, the Kd *"128 on 8 / 64 on 20"* line, the
D-clamp integer into the tag, a full-tuple assertion), so **the script hash moved and the IMAGE hash did
not — re-hashed at close-out: image still `f75e77cf…`, script now `27d6ff76…`.** 🛑 **Quote the script
hash with its moment; the artifact is the invariant** · the builder's dry run and adversary C's
**independent rebuild from the V282 image plus the pre-registration's edit list land on the SAME two
hashes** ·
**page** https://claude.ai/code/artifact/6751b3ba-2098-4c74-894b-b74741ff4565 (v2 — A/C/D1 verdicts, the
taper split, the authority callout) ·
design `docs/specs/design/DESIGN-V293-TORQUE-MODE-2026-09-13.md` · prereg
`docs/review/ADVERSARIAL-V293-PREREG-2026-09-13.md` (written before the image existed) · trace
`docs/traces/TRACE-2026-09-13-lkas-pid-tracked-quantity.md` · arc grounding
`docs/research/ARC-GROUNDING-TORQUE-MODE-AND-ACCEL-TRACKING-2026-09-13.md` · fork side
`docs/research/FORK-LATERAL-DESIGN-FOR-TORQUE-MODE-AND-RATE-TARGET-2026-09-13.md` and the operator's card
`docs/guides/TORQUE-MODE-TOGGLE-CHECKLIST-2026-09-13.md`.

#### The cells — base values read from the record, not from the build script

| cell | STOCK | V282 (the base) | **V293** | what it physically is |
|---|---|---|---|---|
| `0xC62E6` | 7680 (30×256) | **46080** | **0** | the LKAS rate-PID's **feedback saturation clamp**, applied to the two-sample sum `r26` at `0x28FA6–0x28FBE` before `sub r26,r16` at `0x29D78`. Zero forces the rate-feedback operand to **exactly 0 on all three branches** ⇒ `E = 32·setpoint` unconditionally. **The loop is open at every frequency.** Three accessors image-wide (`0x28F96`, `0x28F9C`, `0x28FB8`), all `ld.hu` (zero-extend, so a written 0 reads as 0 — no sign trap), **zero writers**. V279 rev 2 already flew this edit past five adversaries on a V268 base, and the whole span `0x28F7C–0x28FC8` plus `0x29D78` is **byte-identical between V268 and V282**, so that proof transfers |
| Kd bank `0xCB7D4` (all 28 records; live slot 7 = `0xE511C`, X 0/11/22/32, Y 128×4) | 128 | **128** | **0** | the rate PID's **derivative schedule**. With the feedback dead, `dE = 32·d(setpoint)` is a pure **setpoint kick**: one demand-index count near the top of the map is `dE = 32·344/80 = 137`, and at Kd 128 that is `D = (137·128)>>3 = 2192` counts — **87 % of the delivered peak from a single command step.** Zeroing makes `D = (dE·0)>>3 = 0` exactly, at every amplitude, with no clamp involved. **Never edited on any flown build** |
| `0xC61B6` | 10240 | **10240** | **0** | the **D clamp**, the same three-branch `cmp/ble/mov/subr/cmp/bge/ld.hu/subr` idiom as the fb clamp, so a zero bound forces `D` to exactly 0 on every branch. **7 readers** image-wide (4 live in the clamp block at `0x29EE8/EF2/EF8/F02`, 3 inside the dead twin island), **0 writers**. This makes D zero **twice over, by two independent cells** — which is what the pre-registration's A1 clause requires ("D ≢ 0 for any ΔE with EITHER cell alone" is a FAIL). **BYTE-STOCK from stock through V292** |
| Kp bank `0xCB994`, **all 28 records** | 248…717 rising | **flat per slot: 205 / 248 / 266 / 307** (V281 rev 3 flattened each record to its OWN Y[0]; the live slot 7 is **248**) | **120 flat, every record** | the **proportional schedule**. With `fb ≡ 0`, `P = (32·Y·Kp)>>8`; on V282's linear map `Y = 4.3·idx → 1032`, so Kp 120 gives `P = 15480` at idx 240, clipping to the **same 15360 P-rail V282 already has**, and linear below it. **Why 120 and not 248:** at fb = 0 V282's Kp 248 rails from **idx 116**, i.e. it would deliver PEAK TORQUE from 48 % of demand upward — a ×2.07 over-gain on the bottom half of the range. **Why all 28 records and not just slot 7:** the fb clamp is **ONE GLOBAL cell** while Kp is **per-slot**, so a selector that is ever not 7 must land on the same surface, not on zero feedback at a 205–307 Kp railing at 44–58 % of demand. (The selector was MEASURED **7** on the V276 wire and the record says it maxes at 9, so this is a **contingency, not a live defect** — it is bought for ~45 payload bytes.) 🛑 **Kp 119 was rejected by the prereg's own A2 clause**: it delivers 2504, one count below V282's rail, and A2 FAILs if the rail differs by one count or more. 119 stays on the builder's grid as the control showing the **clamp** pins the rail, not the arithmetic |
| `0xC6446` | 512 | **5244** (V84's Lever B) | **2048** | the **r24 ENGAGED rate-lane arm** — r24 is a lag-4 backward difference of torsion-bar torque, unit-weight sibling of the LKAS lane at `gp-0x6b94` ⇒ **1 : 1 at the motor**. On the wire it is a pure **PUMP at 3–7 Hz** (∠+170°) and a near-pure **DAMPER at 18–22 Hz** (∠+9…+15°, 73–86 % of the electronic 20 Hz damping). ⭐ **2048 is not an arbitrary rung: `0xC6440` = 2048 is the DISENGAGED arm, and it reads 2048 on EVERY image including STOCK** — so **V293 sets the engaged arm EQUAL to the disengaged one**, which is a far more interpretable statement than "a number between 512 and 5244". See the dose reasoning below |

#### The byte census, re-derived from the BUILT image by this writer, not taken from the builder's report

**378 differing bytes vs V282 in 183 runs, over 6 CRC blocks** — and it reconciles exactly:

| region | bytes | what |
|---|---|---|
| `0xC62E7` | 1 | the fb clamp's high byte (46080 → 0) |
| `0xC61B7` | 1 | the D clamp's high byte (10240 → 0) |
| `0xC6446–47` | 2 | the r24 arm (5244 → 2048) |
| `0xE4xxx`–`0xE8xxx` | **112** | the Kd bank — 28 records × 4 knots |
| `0xE4xxx`–`0xE8xxx` | **240** | the Kp bank — 28 records × knots, every one 120 |
| `0xC6FFC`, `0xE4FFC`, `0xE5FFC`, `0xE6FFC`, `0xE7FFC`, `0xE8FFC` | **22** | the six CRC trailers |

1 + 1 + 2 + 112 + 240 = **356 payload bytes**, + 22 trailer bytes = **378**. ⚠ **Two of the six trailers
differ in only 3 of their 4 bytes** (`0xE6FFC` `6fe05911` → `df1459ab`, `0xE7FFC` `af54b962` → `1fa0b9d8`),
which is why 6 blocks carry 22 and not 24 bytes — **a run-length scan that requires a full 4-byte trailer
run finds only FOUR blocks and undercounts.** Cells read back from the built image: `0xC62E6` = **0**,
`0xC61B6` = **0**, `0xC6446` = **2048**; Kd slot-7 record `0xE511C` Y = **0,0,0** (V282: 128,128,128);
Kp slot-7 record `0xE5378` Y = **120,120,120,120** (V282: 248,248,248,248), X knots unchanged.

Everything else **byte-identical to V282**: the ×6 map (slot 7 ceiling 1032), the P/sum clamps 15360, the
output clamps 3072, the forward gain 5346, `Ki = 0` (`0xC63E6`), the fb lag pole 923/1560 (its **state
keeps running** — only its clamped output is zero), the output lag 992/507, the override taper, the idx
clamps 240, the 0x14A cave and its rungs **b4–b7** (🛑 **b3 stays V282's ALIASED bit — it is NOT V292's
fb-state rung**), and the `0x1AB` tap of `gp-0x6b38` (= the delivered lane torque `T`). Only the CRC
trailers of the blocks owning the touched cells change.

#### The dose reasoning for `0xC6446` = 2048 — **the orchestrator's ruling, against the design agent's recommendation**

`DESIGN-V293-TORQUE-MODE` recommends **4451** (−15.1 %): with the servo gone the 7.3 Hz gate collapses to
`1.19·(arm/5244)` and 4451 restores it to exactly **1.010**, the criterion. **The orchestrator took 2048
instead, before any image existed**, on three grounds:

1. **A criterion-exact arm carries no margin against the operator's loudest symptom.** The same model
   under-predicted V292's measured 5–9 Hz cost **three-fold** (predicted ×1.03–1.10; the wire read
   ×2.9–4.3 route-normalised, ×1.6–2.2 raw), and that band is the one the operator has just called worse.
2. **2048 is the record's own priced lever** — *"7.3 Hz ring 0.98 → 0.48, no margin or authority cost"*
   (`GRINDING-DEEP-ANALYSIS-2026-09-03` §2–3). It is not a new number.
3. ⭐ **In torque mode the r24 cut is FREE at 20 Hz, and only here.** With the servo present, cutting r24
   costs 20 Hz damping (paired Δζ **−0.044 / −0.075 / −0.086** at κ 0.10 / 0.20 / 0.45 — the record's own
   finding, reproduced to four decimals). With the servo **gone**, removing r24 **RAISES** ζ (paired
   **+0.036 / +0.097 / +0.183**, on 96 / 96 / 100 % of plants). **r24's apparent 20 Hz damping was a
   partial cancellation of the servo's de-damping; delete the servo and it evaporates.** The broader
   (V282-pole-only) family's marginal 21–23 Hz pole at arm 5244 also clears below ~2622.

**BELIEF that 2048 is the better hedge** — the adversarial B surface is briefed to score 4451 and 2048
side by side, so the ruling is falsifiable rather than assumed. ⚠ The lever index's V69/V70 remark stands
and cuts the other way at the *other* end of the range: `0xC6446` = **512** (Honda stock) is **not** a
free improvement — `grind_loop_shape.py` §G's *"5244 → 512 improves both bands"* is **falsified on the
car**, because V70 at 512 put grind #1 back at creep. 2048 is between, and is the first time this cell has
been set there on any built image.

#### The delivered surface — the rail read from BOTH BUILT IMAGES

🛑 **THREE DIFFERENT NUMBERS HAVE BEEN CALLED "THE RAIL" IN THIS RECORD. THEY ARE NOT THE SAME QUANTITY,
AND ONLY ONE OF THEM IS DELIVERED.**

| number | what it actually is | use it for |
|---|---|---|
| **2461** | ⭐ **THE DELIVERED RAIL — the byte-exact steady state through the fade and the output lag, and it reads 2461 on the V293 image AND on the V282 image.** The residue is the output lag's integer fixed-point interval | **this is the one the car delivers** |
| 2462 | the **linear DC** of the same chain — what the output lag's DC gain gives before the integer fixed point settles | a linear cross-check only |
| 2505 | the **structural ceiling** — `min((15360·5346)>>15, 3072)`, the `T_ceil` convention the V279/V282/V292 docstrings print | 🛑 **NEVER quote it as delivered.** Neither build reaches it at fade 254 |

⇒ **Peak authority is ×1.000, not ×0.9992** — the ×0.9992 (2461 vs 2463) in
`DESIGN-V293-TORQUE-MODE-2026-09-13.md` §1.4 compared V293's byte-exact march against a V282 figure
computed a different way. **Both images rail at 2461** from a cold-start state of 0.

🛑 **2461 IS AN AT-REST NUMBER — condition every on-car rail read on SPEED.** ✅ **The SELECTOR question
is CLOSED** by a decompile of the built image: the taper is **ONE stage, not two** — `0x2A13x` carries
`factor = ((tapAB · tapCD) & 0xFFFF) >> 8; S = (factor·S) >> 8`, at-rest 254/256 only because **both halves
return 255 at rest** — and **`gp-0x6803` picks B × D (`0xCBBC4`)**. **The kit memory was right about D; the
tracer's C (`0xCBAE4`) reading was wrong.**

🛑 **BUT THE AXIS UNIT IS STILL OPEN, AND IT IS WORTH REAL TORQUE.** Adversary A read the C/D half's X axis
as speed and **assumed km/h — flagged as its own BELIEF** — which would derate the rail to **2151 at
10 m/s and 736 at ≥ 20 m/s.** The record's on-car tap numbers point the other way: V278 rev 3's
`T_meas/T_sim` is **0.42–0.51 at 3–9 m/s**, and the tap rails at 310 on faster routes. **Do not quote the
derated rails as established.** ⭐ **What is safe either way: the table is IDENTICAL on both builds, so the
V282 : V293 ratio holds at every speed and the trade below does not depend on resolving the axis.**
Because the output lag's floors give an **interval** of fixed points, *"the rail is identical to V282's"*
is scored on **matched trajectories** from a cold-start state of 0, not on a single number.

`T(idx)` in EPS torque counts at the CAN-427 tap, fade `m` = 254 (no driver torque). **The V293 row is the
byte-exact steady state `T_ss`; the V282 rows are the design's `T_ceil` convention** and so print 2505
where the delivered value is 2461:

| idx | 0 | 40 | 80 | 120 | 160 | 200 | 240 |
|---|---|---|---|---|---|---|---|
| **V293 `T_ss`** (Kp 120, fb ≡ 0) | 0 | 413 | 826 | 1237 | 1653 | 2067 | **2461** |
| V293 `T_ceil` (for comparison with the older docstrings) | 0 | 420 | 841 | 1260 | 1683 | 2104 | 2505 |
| V282 at fb = 0 (wheel still), `T_ceil` | 0 | 869 | 1739 | 2505 | 2505 | 2505 | 2505 |
| V282 at 10 deg/s of wheel rate, `T_ceil` | **−385** | 485 | 1355 | 2219 | 2505 | 2505 | 2505 |
| V282 at 20 deg/s of wheel rate, `T_ceil` | **−776** | 94 | 964 | 1828 | 2505 | 2505 | 2505 |

🛑 **"×1.00 of V282's authority" is true of the PEAK and of nothing else.** Three senses, and they
disagree: **peak torque ×1.000** (2461 delivered on both images) · **torque at a given command with the
wheel still ×0.48** below idx 115,
rising to ×1.00 at 240 · **torque delivered on the operator's own recorded episodes ×0.82 rms** on r39's
grinding windows and **×3.6** on loaded high-angle turns, because V282's servo has already nulled there
and V293 does not. **Sense 3 is the one he drives.** No single Kp makes all three ×1.00, because V282's
delivered torque is not a function of the command at all. The fade LERP (`0xCBBC4` slot 7) is the **only**
thing that backs a torque-mode lane off for a driver — there is no error term left to do it — and it is
the same LERP on both builds. At idx 48 V282 delivers 35 counts once the wheel reaches the asked rate and
0 at the null rate; V293 delivers ~492 counts **and keeps delivering them**, receding only as the driver's
own bar torque climbs the fade above |bar| ≈ 512. [EVIDENCE for the numbers; **BELIEF** that this feels
like V276's *"the only way to stop it is to hold the steering wheel very firmly"* — V276 also had a limit
cycle, which this does not.]

#### Predictions on record BEFORE the pass — so no adversary scores against a moving target

- **18–22 Hz wheel ring ×0.285** [0.27, 0.30] on r39's loudest windows, **×0.40** on r6c; the **on-car
  anchor** (engaged ÷ same-route disengaged on V282 routes, reciprocal) **×0.24–0.29**; ring-down
  169 → 43 ms; r6c's 12–17 Hz episodes ×0.80. ζ(20 Hz) 0.030 → **0.157–0.325** by κ.
  ✅ **RESOLVED by `advB3b`: the anchor is an ESTIMATE, not a lower bound.** The r24 lane is **SWITCHED**
  to `0xC6440` when disengaged, **not gated off** — the selector reads
  `g = 1024 if gp-0x671d else 0xC6446 if lateral else 0xC6440` (`0x3ABFE` / `0x3AC08` / `0x3AC12`) — so
  **on V293 the r24 lane is BIT-IDENTICAL engaged and disengaged.** ⚠ **Three residuals keep it an
  estimate rather than a measurement:** V293 still injects `f(cmd)` (the replay sizes the forced ring at
  **3.49** against V282's **10.30** counts); the disengaged reference is **mostly stationary**; and the
  **r26 base-assist arm `0xC6444` also moves with the `0x3AA96` gate** — unresolved.
  🛑 **The same predictor's V292 prediction (×0.535) FAILED on the wire (the loop's contribution went UP
  ×1.20–2.00). The failure is the METHOD's** — the design agent reproduced the published V292 number with
  its own implementation, so it is not a coding difference. **This is the largest single risk on the page.**
- **5–9 Hz wheel band on loaded high-angle windows ×2.10 (r39) / ×1.45 (r35)**, consistent with
  `|1 + L_V282(7.3 Hz)| = 2.04` — the servo's disturbance rejection removed. Stall-class P-rail duty
  0.66 → **0.00**; ripple/level 0.705 → 0.078 **but the denominator grows ×3.6**, so the ABSOLUTE
  6–8.5 Hz tap ripple must be scored too (×0.52 r39 / ×3.2 r35).
- **Outer loop is NOT the risk.** At the operator's live tune (LAF 6.0 / Kp 0.9 / Ki 0.30) V293's margins
  are indistinguishable from V282's: Ms 1.09–1.38 vs 1.04–1.35, PM 64° vs 66° at 28.5 m/s. **No cell in
  the 6 × 3 × 3 grid reproduces V276's 2–4 Hz signature that V282 does not also reproduce.** V276's shape
  returns not as a margin failure but as a **feedforward mis-scaling ×3.17 at 5 m/s** — hence the fork
  preset below.
- **Edit-live control:** regress `|427 tap|` on `f(cmd)·fade` — R² **−4.82 (V282) → +0.92 (V293)**,
  residual 349 → 47 counts; `0x14A` **b7 duty 0.996 → 0.808** is the mover, **b4 (sign r24)** the negative
  control; b6 is **not** pre-registered.
- ⭐ **The lever inside the lever, and the operator is entitled to it before he decides:** sweeping
  `0xC62E6` from 46080 to 0 with Kp 120 / Kd 0 held moves the wheel ring only **×0.299 → ×0.272** —
  **~90 % of the grinding benefit is Kd = 0 and the Kp re-level, not the clamp.** The clamp is what
  changes the delivered **quantity** (the session's other goal) and is nearly free on the ring.
- 🛑 **No intermediate dose exists.** `0xC62E6` is a **clamp, not a gain**: a small non-zero value is not
  "less feedback", it is a **Coulomb relay on sign(wheel rate)**. Swept byte-exact at 256/512/1024/2048/
  4096, every value is worse than zero on every column, and with the command frozen the relay **ADDS**
  18–22 Hz (×1.005–1.079) and 5–9 Hz (×1.02–1.10) motion. **The cell is effectively binary and 0 is the
  right end.**

#### READ IT BY — the first drive is an IDENTIFICATION drive, not a symptom drive

1. **Identification first** (fork memo §3.5): hands-off, laterally engaged, **≥ 400 frame pairs per |τ|
   bucket in ≥ 4 buckets to |τ| 0.5, both signs** — then fit LAF by instrumental variables against
   `modelV2.action.desiredCurvature·v²`. **Do not identify LAF from `torqued`**: its buckets do not fill on
   this car and its estimate is a long-filter TLS through central buckets on a plant whose gain has just
   changed discontinuously. Then the tune, then symptom scoring.
2. **The edit-live identity, on every engaged frame:** `T_tap = f(cmd)·taper`, with
   `sign(T) = −sign(cmd)` agreement ≈ 1.00 proving the feedback is dead. **T saturating below the map top
   means the map is not the live source.**
3. **The ring by the DRIVE-CONTROLLED measure the V292 flight read established** — engaged 18–22 Hz
   amplitude ÷ the **SAME route's lateral-disengaged** amplitude (V282 reads **3.4–3.9** on r6c/r39/r35;
   V292 read 4.1–6.8), plus present-window amplitude vs r6c (V282 ×1.0–1.05, V292 ×1.07–1.38) and the
   14–15 Hz line excess in dB. 🛑 **NOT the driven half-peak decay** — the V292 read showed it is confounded.
4. F7 and tap ripple/level at |angle| ≥ 30°; a 1–4 Hz line in command **and** angle; b4–b7 duties as the
   r24 control.

**THE SENTENCE A NULL LICENSES** (write it down before the drive, per the design law):
> *If the 18–22 Hz ring's amplitude and ring-down are unchanged with the LKAS loop open on every frame —
> the edit-live identity holding — then the 20 Hz object is not the LKAS loop's, and the whole in-loop
> class, V38 → V293, is closed.*

**REVERT IF:** grinding unchanged (**the operator's word, not a band**) · the 6–9 Hz ripple returns
(F7 ≥ 2/100 s **or** ripple/level ≥ 0.25) · **a 1–4 Hz oscillation of command and angle** — the V276
signature, i.e. the outer loop; the fix is the fork preset, not the firmware, **but the drive stops** · a
10–18 Hz line · a darty or loose feel · a one-sided pull at rest · any EME or DTC.
🛑 **It licenses no claim that the grinding or the stutter is fixed. The operator scores the symptom.**

#### The fork side — a TOGGLE CONFIG, no fork code, and the mismatch is not symmetric

**`analysis-2020accord/reference/toggle-config_V293_torque_mode.json`** — a Galaxy toggle backup (a DELTA of
10 keys) restored through Galaxy → toggle backup → Restore, then restart openpilot; the revert file
`toggle-config_V282_rate_servo_REVERT.json` sits beside it; both are written and round-trip checked by
`tools/make_galaxy_toggle_config.py`. The card is `docs/guides/TORQUE-MODE-TOGGLE-CHECKLIST-2026-09-13.md`.

🛑 **Three mechanisms in one day; this is the one the operator asked for.** It shipped first as a param
(`AccordEpsTorqueMode` plus four sliders), was reworked onto Testing Ground 9 the same afternoon, and the
operator rejected that too — *"way too complicated for what should just be a toggle config file"* — so fork
commit `3d1a3d0c7` was force-removed. **Dom `4247cb09e` carries nothing torque-mode-specific**;
`starpilotLateralState.epsTorqueMode @8` never shipped. The config: `AccordRatePlantFF` **0** (the switch),
`SteerKP` **0.3**, `AccordTorqueKi` **0.15**, `SteerFriction` **0.00**, `SteerLatAccel` 6.0, and pins
(`ForceAutoTuneOff` 1, `ForceAutoTune` 0, `AdvancedLateralTune` 1, `KeepLearnedLatAccelOffset` 1,
`AccordTurnFFTaper` 0) that were already his values. A delta because the restore applies only the keys
present and a full backup would drag `SteerRatio` back to 16.33 (route 6f: 16.88).

> **The one rule: the torque config may be live only while a torque-map EPS image (V293 or later) is in
> the ECU.** Going TO V293: **flash first, restore the config second, restart.** Reverting: **restore the
> REVERT config first, restart, flash second.**

| state | consequence |
|---|---|
| torque config + rate-servo image (V282/V292/stock) | 🛑 **OVER-DELIVERY** — feedforward **×2.55** at 15 m/s / 0.9 m/s², measured from the fork code, inside the record's ×2.4–4.3 band. **Nothing downstream catches it**: `opendbc/safety/modes/honda.h` applies no magnitude, rate, driver-torque or RT-window limit to `0xE4`. **Never create this row, not even for the drive to the flashing spot** |
| installed tune + torque-map image (V293) | **starvation on a held curve** (V293 delivers ~½ per command below idx 116 and the integrator carries the shortfall) and **×3.17 the turn-in rate at 5 m/s**. Recoverable, not safe. This is where a Safe Mode trip lands you with V293 in the ECU |

**Safe Mode DOES reset this config** — all ten keys are in `SAFE_MODE_MANAGED_KEYS` (`starpilot/common/safe_mode.py`), so a Safe Mode trip puts `AccordRatePlantFF` back to 1 and the tune back to its defaults. With V293 in the ECU that is the installed-tune-on-a-torque-map state (starved on a held curve, over-rated on turn-in; recoverable, not safe); on a rate-servo image it is the correct state. Either way it is a route OUT of the torque config, never into it.

⭐ **Attribution from the wire, no code flag** (`v293_flight_read.py` §0, negative-controlled on r6f):
`initData.params` key by key (an `Accord*` key at its default is ABSENT — `AccordRatePlantFF` absent means
ON); **`torqueState.p / torqueState.error` = `SteerKP` at 100 Hz, exactly** (the fork logs `error_with_lsf`
and feeds the same number to the PID; r6f reads 0.9000 over 42,905 frames, IQR [0.9000, 0.9000]); and the
median `f/D` ≥ 0.75 branch read. The `customReserved9` Testing Ground heartbeat is informational only.

🛑🛑 **A STANDING FORK DEFECT, FOUND BY B6 AND LIVE ON V282 TODAY — not a V293 problem.** StarPilot feeds
**`error_with_lsf`** (= `error·(1 + lsf/kp)`) into `get_friction`, where upstream openpilot feeds the
**raw** error. The friction compensator's gain is therefore **`(friction/0.30)·(1 + lsf/kp)`**:
**×17.9 at Kp 0.3 and 5 m/s** — and **×6.6 at the operator's LIVE Kp 0.9, on the car right now.**
⭐ **A lower Kp makes it WORSE, not safer** (the loop gain is minimised near Kp ≈ 1.0), which inverts the
preset's own rationale for Kp 0.3. **Repair: preset friction 0.01 → 0.00** ⇒ PM 22.8° → **42.2°**,
Ms 4.32 → **2.06**, gain margin **×1.40**.

Provisional first-drive tune — **the four Galaxy sliders, set by the config** and re-tunable between drives
(restore the config, then adjust): LAF **6.0** (🛑 carried over so the first flight is not also a gain change
— **not an identification**; on a torque actuator the DC gain is finite and should come out *lower*),
friction **0.00 (B6's repair, applied)**, Kp **0.3** (🛑 **its stated rationale is falsified by B6 — see
above**; the rule is friction 0 AND Kp ≤ 1.0, both), Ki **0.15**. **Net command at 15 m/s / 0.9 m/s² comes out
×0.929 of today's** at those values — the bigger feedforward is more than paid for by the Kp, Ki and friction
cuts, but that is **a coincidence at one operating point, not a safety margin.** `SteerRatio` stays **16.88**
through identification; with the rate-plant branch off its second consumer is gone so the level's
sensitivity roughly **halves** [BELIEF, from the structure].

#### 🛑 ADVERSARIAL PASS — COMPLETE. **CLEARED OVER ONE DISSENT.**

> **VERDICT: V293 is CLEARED as the flight candidate over ONE DISSENT (B2 as written), with V282 the
> fallback, the fork TOGGLE CONFIG (`toggle-config_V293_torque_mode.json`: rate-plant FF OFF /
> LAF 6.0 / friction 0.00 / Kp 0.3 / Ki 0.15 — existing sliders, no fork code) MANDATORY, the first drive an IDENTIFICATION drive, and the low-speed 1–4 Hz
> signature the first revert trigger. The decision to fly is the operator's. Nothing here licenses any
> claim that the grinding or the stutter is fixed — the operator scores the symptom; the pre-registered
> read and the terminal null sentence stand.**

**`advA3` PASS (A1–A4) · `advC3` PASS (C1–C5) · `advD3` PASS (D1–D5) · `advB3` / `advB3b`: B1, B3, B4, B5,
B7 PASS, B8 reported, 🛑 B2 and B6 FAIL AS WRITTEN — both adjudicated below.** Full table:
`docs/review/ADVERSARIAL-V293-PREREG-2026-09-13.md`.

- **A — ARITHMETIC: PASS on A1–A4.** The clamp block **simulated from its own decoded bytes over 4,023
  int32 states gives ZERO non-zero operands** — and the capable-null control is real: **V282 at 46080
  gives 4,012 on the same sweep.** `D ≡ 0` by **each cell alone**. The `0x2A0C6` damper mode is
  **unreachable by three methods**, including **zero LE32 hits of `0xFEDF17F6`** — which closes the
  tracer's residual on it. **Rail 2461 = 2461** on matched cold-start trajectories; **P first rails at
  idx 239**; linear fit **10.336·idx − 1.89** (max residual 2.19 counts, accounted for); worst product
  ×495 inside int32; the code region byte-identical; **b3 is V282's aliased `ld.w gp-0x3680`**; the tap
  (`gp-0x6b38`) under-reads by 0–7 counts.
- 🛑🛑 **A's CARRIED FINDING — NOT GATED, AND IT CHANGES HOW THIS BUILD MUST BE DESCRIBED.**
  **V293's sub-rail slope is 10.34 counts per demand index against V282's 21.35 at `fb = 0`.** Below
  idx 116 **V293 delivers 0.47–0.49 of V282's STALLED-WHEEL torque** (at idx 58: **598 vs 1236**), meeting
  it only at idx 239–240. In A's own words: **"the peak is identical and needs twice the demand to
  reach."** ⇒ 🛑 **DO NOT WRITE "AUTHORITY UNCHANGED" ANYWHERE ABOUT V293**, and **a page that shows only
  the rail is misleading** — the sub-rail surface is half of V282's against a wheel that is not moving,
  which is precisely the condition the driver feels at a stall.
- **C — BUILD AUDIT: PASS.** The **independent rebuild from the V282 image plus the pre-registration's
  edit list is byte-identical** and lands on both reported hashes. Non-blocking findings, each recorded
  because they are exactly the class this audit exists to catch: the **substantive assertion census (63)
  is overstated by 23**; **seven single-knot mutations are invisible to the assertions** (a knot could
  move and no assertion would fire); **the tag does not encode the D-clamp integer**, so two builds
  differing only in `0xC61B6` would carry the same tag; and two docstring errors. 🛑 **None of the four is
  in the artifact** — the image is what the pre-registration specifies.
- **D — INTERLOCKS: D1 PASS, and the number is what makes it one.** This was the clause most likely to
  return do-not-flash, because a torque-mode lane holds full commanded torque however fast the wheel
  already moves, so **dwell at the rail rises even though the peak does not.** The census found the
  mechanism and then bounded it: the **soft-EME integrator `gp-0x3570` in the shaper `FUN_00042af8`**
  arms **SM2 at `|I>>15| ≥ 15361`**, integrating the excess of `|cmd|` over
  `max(corridor, IIR, boost floor 5120)`. ⭐ **The LKAS lane's rail (≈ 2481 at the shaper's input) cannot
  reach the bound at all.** The only band V293 newly opens is **`5120 < |cmd| ≤ 5325`, and it needs
  75 ms of CONTINUOUS residency**; SM2/SM3 self-clear; the energy budget `FUN_0007b022` is unreachable;
  every interlock cal is byte-identical to V282. ⚠ **D5's wording is FALSE but INERT** — the dead twin
  island *does* read `0xC61B6`; it is uncalled, so nothing follows.
- 🛑🛑 **B6 — THE OUTER LOOP: INTERIM FAIL ON THE BUILD + PRESET PAIR AS SHIPPED. THE FIRMWARE IS NOT THE
  DEFECT; THE FORK IS.** At **5 m/s, κ 1.00, τ 0.20 s the outer loop's phase margin is 22.8°**
  (Ms 4.32, crossover 0.82 Hz). **Cause:** StarPilot feeds **`error_with_lsf`** (= `error·(1 + lsf/kp)`)
  into `get_friction`, where upstream openpilot feeds the **raw** error — so the friction compensator's
  gain is **`(friction/0.30)·(1 + lsf/kp)`**, i.e. **×17.9 at Kp 0.3 and 5 m/s.**
  ⭐ **AND A LOWER Kp IS WORSE, NOT SAFER** — the loop gain is minimised near **Kp ≈ 1.0**, so the
  preset's "Kp 0.3 is the conservative choice" reasoning is **backwards**. **The repair is on the fork
  side: preset friction 0.01 → 0.00** ⇒ PM **42.2°**, Ms **2.06**, gain margin **×1.40**.
  🛑 **RE-SCORED AT THE MEASURED τ AND AT THE REPAIRED PRESET: B6 STILL FAILS AS WRITTEN — AND IT IS A
  BROKEN CHECK THAT FIRES CLEANLY.** V293 at friction 0.00 breaks **3 of 10** controller-loop cells (worst
  **PM 33.2°**, k30 1.09, kU 1.80 at 5 m/s / τ 0.25) — and **V282, at the tune it is actually flown with,
  breaks 3 of 10 too** (worst **PM 35.6°**, k30 1.12, kU 1.74 at 28.5 m/s / τ 0.22). On the path-following
  channel **both** go unstable inside [0.5×, 2×] (kU 1.31 vs 1.27); the friction repair is worth **×1.58
  on k30.** ⇒ **Scored on its INTENT — V293's outer loop no worse than the build on the car — B6 PASSES.**
  ⚠ **Residual, named not closed: the creep margin at 5 m/s is only ~10–20 % of plant gain on BOTH builds,
  and the failure mode there is the V276 1–4 Hz signature — the FIRST THING TO WATCH, at low speed.**
  ⚠ **The verdict was conditional on τ ≥ 0.18 s, and τ = 0.20 s was the operator's `SteerDelay`
  toggle ECHOED BACK, not identified** (the Honda port's prior is **0.10 s**).
  ✅ **τ HAS SINCE BEEN MEASURED** (`rlog-tools/studies/grind/TAU-ACTUATOR-DELAY-2026-09-13.md`, six
  routes): **258 ms** [251, 264] at 3–8 m/s, 232 at 8–15, 211 at 15–25, **182** at 25+. **The condition
  τ ≥ 0.18 s holds at every speed band, and with margin (258 ms) at the 5 m/s point where the FAIL sits.**
  ⚠ **Not a clean substitution** — the same report finds the path is **not a pure delay** (three
  estimators differ by up to 100 ms; the fitted pole is **1.4–4.3 Hz, the torque controller's own
  bandwidth plus plant, NOT the EPS servo**) and says to use **`tau_eq(f)` at the crossover**, not a
  scalar. **B6's premise is satisfied on the best evidence available; the re-score settles the verdict.** ✅ **The 1–4 Hz V276 signature does NOT reproduce on frequency** — every predicted cycle sits at
  **1.21–1.25 Hz**. ⚠ **The clause's literal "[0.5×, 2×] true gain" wording is BROKEN** (V282 fails it at
  28.5 m/s, κ 2), **but the V293 FAIL does not rest on it**: it sits at **κ 1.00, where V282 reads 40.1°.**
- **B3 PASS** (delivered before `advB3` died): **rail ×1.000000 by three methods**, slope **0.641212
  counts per CAN count**, the P clamp binds at **idx 239**.
- **B1 PASS at r24 = 2048** — **0 unstable fits on every family and every κ**; **4451 has 5 unstable on
  the broad family at κ 0.45.** ⚠ The literal `ζ < 0.05` clause is **broken** — it condemns the FLOWN
  V282 on **250/250** and **12/12** — so it was scored as *"no unstable fit and no worse than V282."*
  ⚠ **The both-poles family at κ 1.45 is EMPTY (n = 0), hence unscoreable** — the κ dispute is not
  settled by this pass, it is sidestepped at one end.
- **B5 PASS at r24 = 2048** — the 5–9 Hz rise is **×1.50–1.59 vs V282** and **×1.05–1.13 vs STOCK**,
  **under both thresholds** (the clause needed ≥ ×1.6 **and** ≥ ×1.2 together); **4451 trips the first leg
  on r39.** ⭐ **The rise is BROADBAND and peakiness is UNCHANGED** — structurally different from the
  resonant 7 Hz re-arm V292 produced, which is the distinction the operator will actually feel.
- ⭐⭐ **B1 AND B5 TOGETHER VINDICATE THE 2048 RULING.** The dose was recorded above as **BELIEF** against
  the design's criterion-exact 4451, with B briefed to score both side by side. **It did, and 2048 wins on
  both clauses while 4451 fails each.** That BELIEF is now **EVIDENCE** on B1 and B5.
- **B4 PASS — the THINNEST margin in the pass.** Ripple/level on loaded turns **0.028 / 0.034 / 0.048**
  against the 0.25 gate (V282 0.019 / 0.013 / 0.099; **stock 0.044 / 0.033 / 0.087 — V293 sits BETWEEN
  the two**); predicted F7 **≈ 1.24 /100 s** against 2, **a margin of only ×1.6 through a nonlinear
  mapping.**
- **B7 PASS** — **0 of 250** plants with ζ < 0.10 in 10–18 Hz; 13–17 Hz **×1.058** max vs V282 against a
  ×1.5 gate. (V292's rejected number on the same band was ×1.9–2.1.)
- **B8 reported** — the command-driven 18–22 Hz torque is **×0.055–0.137 of V282's ring and has NO POLE:
  it cannot ring.** This is the residual the operator may still feel with the loop open, and it is small.
- 🛑 **B2 FAIL AS WRITTEN — ADJUDICATED PASS ON INTENT, AND THE DISSENT STANDS.** Uncalibrated ring
  **×0.285** (r39) / **×0.403** (r6c); the mandated V292 calibration (**×1.90–3.64**) ⇒ **×0.54–1.04 /
  ×0.77–1.47** against the ≤ ×0.50 gate; the open-loop calibration (×1.64) ⇒ 0.47 / 0.66; **the on-car
  anchor, no predictor, re-derived independently: ×0.237 / ×0.285 / ×0.265.**
  **Why it was adjudicated rather than settled by the broken-check rule:** B2 does **not** condemn a flown
  build, so that rule does not reach it. The calibration factor was measured on **V292, a build that did
  NOT open the loop** — the fit family's error there is in how a feedback pole reshapes the return ratio
  at 20 Hz, **an error with no channel when the operand is identically zero** (`|S| ≡ 1` is an identity the
  code region's bytes prove, not a fit). Transferred to the one fully-open-loop configuration the car has
  been measured in, **that calibration over-predicts the measured ring by ×1.3–2.0 — the calibrated
  predictor fails a measured case.** On the clause's intent (the ring at least halved) the direct on-car
  measurement reads ×0.24–0.29 and the command-driven residual ×0.06–0.14, **both EVIDENCE rather than
  model.** 🛑 **The V292 precedent is stated, not hidden: V292 was ALSO cleared over one dissent and then
  failed on the wire on clauses the model had passed — which is exactly why this candidate's ring claim
  rests on the car's own open-loop measurement and NOT on the replay.**
- 🛑 **Agent note: `advB3` DIED of an OUT-OF-MEMORY error mid-run**, after delivering B3 and the B6
  sub-check; **`advB3b` completed B1, B2, B4, B5, B7, B8 and the B6 re-score at the repaired preset.**
- 🛑🛑 **TWO RECORD DEFECTS `advB3` FOUND ON ITS WAY DOWN, both in machinery other results rest on.**
  **(a) The module-default `B(f)` fit is BAD** — at `nb = 1, nd = 4` it returns rms `ln|B|` **0.54**,
  phase error **38°** and **a spurious UNSTABLE 4.5 Hz root**; **use the design's `nb = 1, nd = 3`**, and
  re-check anything fitted with the module default. **(b) `r24_plant_refit.py` CANNOT REGENERATE
  `r24_plant_refit.json`** — its `fit_B(nb=4, nd=2)` now raises on the properness guard, so **the
  pre-registration's own named reference family for B1 is not reproducible from its own script** and the
  JSON on disk is an artifact with no working producer.
- **Golden model:** contract re-verified and **moved 90 → 94 symbols** this close-out, because the LKAS
  rate PID itself was finally added (`lkas_rate_pid_tick`, `lkas_rate_pid_surface`, `lkas_rate_lerp`,
  `lkas_output_lag`) — closing the gap that had left V288's and V289's mirrors with no caller. The
  `_self_check()`+`_demo()` hash is **unchanged**, and an independent march reproduces V293's surface.

_Four independent agents on disjoint surfaces (A arithmetic · B unit/scale + GATE 2 closed-loop · C build
audit · D interlocks/downstream), FAIL criteria fixed in `docs/review/ADVERSARIAL-V293-PREREG-2026-09-13.md`
**before the image existed**, with a FAIL on A, B(1–6) or D(1–4) defined as **DO NOT FLASH**. **Two clauses
did fail as written and neither was quietly dropped: B6 was voided by the kit's standing broken-check rule
because it condemns the FLOWN build by the same count, and B2 was adjudicated on its intent with the
dissent kept on the page.** The pass was structurally able to return "do not flash" and is on record as
having fired twice. **What it licenses is a candidate handed to the operator, not a recommendation to
fly — that decision is his.**_


---

### V294 — ACCELERATION TRIM on the V293 torque map: the tick difference of the lag-filtered wheel rate through the stock P gain, the feedforward byte-exact  (2026-09-20, BUILT; ✈ **FLEW 2026-09-29, route `75604b0a432fdc89_00000071--a7b8ba5d9d` (tag `r71b_v294`, 801 s laterally engaged, fork `Dom 20d24ab79` + the r1 config: generic torque controller Kp 0.90 / Ki 0.30 / LAF 14 / friction 0.011, every Accord torque-mode term off, VSR map level 16.84).** Attribution from the wire, EVIDENCE: FF identity R² 0.9868 (0.998 low-accel), the pre-registered E3 trim read **+0.210 [+0.208, +0.212] T counts per deg/s² vs modelled +0.211**, trim scale 0.964 of the byte-exact march, the inverted-operand control 125.6 vs 7.5 counts rms, no EPS fault on 101,868 frames, max tap 1464 (60 % of the rail). **Operator, verbatim:** *"No grinding or stuttering!"* · *"Jerky on hard turns at medium speed"* · *"Loose on straights and turns at low speed."* · *"Loose/understeer at highway turns."* **Bands (`studies/v295/flight/V294-BANDS-r71b.md`):** the pre-registered outcome HELD — 1.6–3 Hz hard-turn wheel-rate energy ×0.56–0.91 vs r75/r76 at matched speed × demand (still 2–3× V282); no 2.34 Hz limit cycle (a rate-only 1.95 Hz +10.3 dB line on hard curves > 15 m/s, the command does not share it); HF the quietest of the class (ring presence 0.5 %, engaged/disengaged 1.23, F7 0.00, tap ripple ×0.04 of V282, 13–17 Hz ×0.88); the 1–4 Hz angle-prominence clause passes in all four bands (first V293-class flight to); P2 fired on ONE line, 15.6 Hz on the tap +6.1 dB, localised to a hands-on near-full-lock manoeuvre at 0–1.8 m/s (coherent with the bar, not the command); dwell-then-jump events 5.7–18.6 /min (V282 0.2–0.6); **the OUTER loop under-delivers: tracking gain 0.80–0.83 at 8–22 m/s, turn-hold act/plan 0.67–0.69 (orchestrator's own check 0.69 / 0.69 / 0.91 at 8–15 / 15–22 / 22+), straight delivery 58 %, integrator share 25–41 %, J 0.417 = V282's level.** The counterfactual (harness, same road) says the trim changes tracking gain by ≤ 0.004 vs V293: the under-delivery is the fork's feedforward level on this surface (LAF 14 measured through the rate servo), not the trim. **Plant re-identified on this drive (`studies/v295/plant/`): OVERDAMPED and friction-dominated** — J ≈ 0.2 T/(deg/s²) (only at 0–5 m/s; = the prior 8e-5 u), b 4.9/5.2/9.8/20.7/26.4 T/(deg/s), k 6.5/20/24/80/56 T/deg, Coulomb 76/13.5/15.8/7.9/4.4 T at 0-5/5-10/10-15/15-22/22+ m/s (b high ×1.7–1.9 and Fc low ×0.5 above 10 m/s by the estimator's own control); ζ_open 1.3–4.0, NOT the prior's lightly damped 2 Hz mode; nothing above ~8 Hz identifiable. **The literal goal metric (cmd vs wheel angular acceleration) cannot score a firmware edit from ordinary driving** (`studies/v295/metric/`): above 1 Hz it is the fork's P term reacting to the wheel (α leads the command by 20–60 ms; 0.92–0.96 R² on the fork's P), below 1 Hz 55–95 % of the command variance is k·θ and 0–3 % J·α; the firmware-attributable read is the trim-footprint regression (V294 |K| 0.193 at 0.3–1 Hz, 0.128 at 1–3 Hz, within 7° of design phase; V293 null ≤ 0.040). Also measured: the 0x18F rate is rack-side — κ = d(angle)/dt ÷ x/8 = 1.16 on centre, 0.965 beyond 80°, every build.)

🛑 **FAILED ITS STATED GOAL — operator's ruling 2026-09-30:** *"V294 was designed to track angular acceleration. If it doesn't do that, it failed."* The loop gain on acceleration never exceeds 0.63 at any cal value; what the build is, in loop terms, is V293's torque map plus WASHOUT damping above 2 Hz (`r26 = dt·ω_p·(ω − ω_lp)`): it reaches the 2–2.7 Hz jerk mode and nothing slower, so it feels like torque mode on everything slow. The name promised tracking the structure cannot deliver. Scored as a damping trim that flew clean (no grinding/stutter), not as a tracking build. See STATE's evening 2026-09-30 box for the loop-terms reading and the cave class that follows.

**Class — the first build to close a NEW loop variable in the EPS.** V282–V292 tuned or opened the EPS *rate* loop; V293 deleted it; the fork's rev 2–6.4 tried to replace it at 100 Hz through a ~60 ms round trip and could not damp the 1–2.7 Hz wheel mode. V294 puts a loop back at 1 kHz **on acceleration**, through the stock PID's own P gain, with V293's torque map untouched: `r26 = clamp(s_new − s_old, ±1024)`, `E = 4·sp − r26`, `P = (E·960)>>8 = 15·sp − 3.75·r26`. Not a re-run of any flashed lever: the operand (a tick difference of the lag state) has never existed on any image; no build has run Kp 960 or a 2 Hz fb pole. Nearest precedents: V289/V291 moved the same pole (25 / 9.94 Hz) with the SUM operand live — a different loop; V282's D term was an acceleration feedback on the ERROR (setpoint kick, 67 % clamp) at 48.7 P-counts per washout count vs this trim's 2.08 P-counts per x-count above 2 Hz (7 % of V282's rate loop; −26.7 dB at 20 Hz).

**base** V293 (`_v293_…TORQUEMODE.FB0…_plain_image.bin`, `f75e77cf…`) · **image** `3143616d5b79bdb7648d8e4d32e48420c7b481b18325178e89d1853589dbdd85` · **rwd** `a2b418f061160f66ffaa8ac541a478d43771fcbd004a92dc3d7a071cfd9f706a` (`39990-TVA,A160-V294-V293BASE-ACCELTRIM.SUBR.SHL2-FB.DIFF.C1024-POLE.2.0HZ.1011.567-KP.FLAT.960.ALL-KD0-R24.2048-MAP.LINEAR.TO6X.TORQUE.TAP-0x13000-0x100000.rwd`, **exactly one on disk**) · script `analysis-2020accord/builds/v108_plus/build_v294_tva.py` (159 assertions, self-census 66 substantive / 89 vacuous / 4 tautological — adversary B counts 41 substantive by entailment; zero-edit control reproduces V293 bit for bit; **20/20 mutations caught**, four of them added from adversary B's misses) · design `analysis-2020accord/studies/v294/v294_design.py`.

| where | V293 | V294 | what |
|---|---|---|---|
| `0x28FA4` **code** | `add r9,r26` c9d1 | `subr r9,r26` 89d1 | r26 := s_new − s_old (was s_old + s_new): the per-tick CHANGE of the lag-filtered wheel rate = acceleration through the lag pole, ×b/1024 |
| `0x29D76` **code** | `shl 0x5,r16` c582 | `shl 0x2,r16` c282 | E = 4·sp − r26 |
| `0xC62E6` fb clamp | 0 | 1024 | bounds the trim at (960·1024)>>8 = 3840 sum counts = 615 delivered = 25 % of the rail |
| `0xC63E8` fb-lag pole a | 923 (16.5 Hz) | 1011 (2.03 Hz) | the acceleration bandwidth |
| `0xC63EA` fb-lag gain b | 1560 | 567 | the trim gain (K_α/J = 1.0 at the BELIEF scale of 8 x-counts per deg/s) |
| `0xCB994` Kp bank ×28 | 120 flat | 960 flat | (sp<<2)·960 ≡ (sp<<5)·120 = 3840·sp for every 32-bit sp — **the feedforward is bit-identical** |

**314 diff bytes** = 2 code + 4 cal + 280 Kp + 28 CRC over 7 blocks; exactly two bytes below `0xC0000` differ in value. Kd 0 + D clamp 0 (no jerk term), Ki 0 (no rate term), r24 2048, map, 427 tap, 0x14A cave: byte-identical.

**Design (EVIDENCE for the algebra and the integer mirror; BELIEF for the plant J 8e-5 / k(v) / light b 0.0006):** with T = −K·H·α and H a LAG, J_eff = J + K·Re H and b_eff = b − K·ω·Im H, so every degree of loop lag turns the trim into damping; delayed RATE feedback anti-damps past 90° (V282's 20 Hz crossover resonance). Pole sweep at K_α/J = 1: ζ of the wheel mode ×0.81…1.28 (5…26 m/s) at the stock 16.5 Hz pole (inertia dominates below 5 Hz: WORSE at low speed), **×1.02 / 1.16 / 1.49 / 1.82 / 2.05 at 2.0 Hz**, ×1.13…1.93 at 1.4 Hz. Shipped 2.0 Hz. Rigid-body loop gain of the trim: max 1.7 at the 2.4 Hz resonance (that IS the damping), −180° crossings at 24–35 Hz with |L| 0.02–0.05 (from the plant's own s², not the trim). int32 margin at the ±12000 rate guard 4.06×. The difference operand settles to EXACTLY 0 at every steady rate (no floor bias, unlike the sum's 2434 at x = 80).

**Adversary A's two framing corrections, adopted:** (i) the 25 % cap binds only at ≥230 deg/s of wheel rate (measured peak 42–56; r71's limit cycle 88); through the whole chain the trim is **1.85 T counts per deg/s of 2 Hz-band rate** = 0.0007 torque/(deg/s), a damper comparable to the wheel's own (~18 counts at 10 deg/s, 163 at 88) — the right size for a ζ lever, and it makes the wire read a REGRESSION over the drive, not a per-frame read; (ii) at 2–3 Hz the trim is ~97 % damping / 26 % inertia; pure inertia only below ~1 Hz.

**Adversary B's census (positive-controlled, on the built image):** every changed cell private (3/1/1 accessors, zero writers, base and built accessor sets identical, all three cal cells in FLASH so no register-indirect write reaches them); the 0x14A cave reads the delivered torque and four non-PID cells, **not** the published P/I/D cells (zero readers image-wide; S read once in the orphan island); the fb state `gp-0x3d30` has one load and one store, both in the filter, and no reset block touches it; no governor/EME function reads any changed or rescaled cell; V293's D1 conclusion (lane cap 3072 cannot drive soft-EME wind-up) survives. **The one new behaviour:** up to 616 counts at ZERO command (V293: 0; V282 flew 2463) — so if the base assist were within 616 counts of the 5120 EME floor and the wheel ramped hard for 75 ms, V294 enters the 5120–5325 band V293 could not; bounded, 0.25× V282's flown exposure. After a filter BAIL the first tick's operand equals the fresh state (22–1023 counts, one tick, then the 5 Hz lag). **Defects (reports):** substantive count 41 by B's entailment census; `decode_one` mis-decodes the 6-byte `mov imm32` (neither V294 decode window contains one); the record's 30th `gp-0x6a56` access at `0x14B1E` is `jarl 0x5E0C8,lp` — the count is 29 (erratum added to the trace).

**The instrument (on the wire, untouched):** `residual = T_tap − FF_V293(idx)·taper` is the trim on every engaged ramped frame; regressed on −(0x18F rate through a 2 Hz low-pass, differenced): predicted slope 1.85 T counts per deg/s, FF identity R² ≥ 0.98 on low-acceleration frames = LIVE, RIGHT SIGN. Flat = not live (nothing else licensed). **Positive correlation = SIGN INVERTED: stop, revert to V293.** A new line anywhere in 5–30 Hz = the revert signature. Outcome: 1.6–3 Hz wheel-rate energy in hard turns vs r75/r76, predicted down — the operator scores the feel.

**Risk, plainly:** two code bytes change (in place, same length — V57/V104's class); the physical scale is BELIEF (K_α/J 0.5 / 1.0 / 2.0 at 4 / 8 / 16 counts per deg/s; the 25 % cap is scale-free); non-zero lane output at zero command while engaged (above); the first drive is on a REVERTED fork (two things change at once; the residual attributes the EPS edit regardless).

**Third adversary (2026-09-21, Opus with GhidraMCP reconnected; the operator clarified the subagent cap was on Fable only):** C1/C2/C4/C5 PASS from the real decompiler — both edits and their following instructions as claimed, all 1874 instruction boundaries of FUN_00028ea6 identical to V293 (two texts differ), the diagnostic packer at 0x4E82E is a pure record with no threshold, the cell census matches; one refinement: `0x2A0C8 cmp r0,r26` is a second in-function reader of the operand on the unreachable `gp-0x680a == 1` damper lane (zero writers, boots 0). **C3 was reported FAIL — "x = 1.0–1.7 counts per deg/s, the trim 5–8× weaker than designed" — and is WITHDRAWN on the wire.** Its chain identified the frame at gp-0x14ce as 0x14A; the record places the 0x14A buffer at gp-0x1518 (`FUN_00057b24(gp-0x1518, 8, 0x14a)`, TRACE-2026-08-13-v100-6ad6-and-ivar6). The direct measurement — three V292 routes (6d/6e/6f) where the rate loop was live and the lane delivers −4.80 T-counts per x-count — reads **x = 7.1–7.8 counts per deg/s at every rate bin from ±2 to ±12 deg/s** (`analysis-2020accord/studies/v294/x_scale_from_v292_wire.py`; median of 15 bins 7.5). **The design's 8 stands, upgraded from BELIEF to EVIDENCE; K_α/J = 1.0 at 8 is 0.9–1.0 at the measured value; no re-cut.** C's ISR reading (the rate former differences a 16384-count/rev position at ~3 ms → 1 count per deg/s of that shaft, ×1.6978 to x) is consistent with 8 if that shaft is geared ~4.71:1 to the steering wheel (the record's 4.7121 × 1.6978 = 8.00). **Adversary C then retracted C3 from the bytes (advC_report2.md): the 0x14A rate field is written by FUN_00055a98 as `(gp-0x69ea) >> 3` at 0x55B48 with gp-0x69ea = −gp-0x6a56, so the bus field is −x/8 and **x = 8.00 counts per deg/s exactly**; the ±1500.0 plausibility bound there × 8 = 12000 = the operand's own clamp. The 0x14A buffer is gp-0x1518 (checksum call with the literal 0x14a); gp-0x14ce belongs to a table-dispatched frame of unresolved ID. The rate former differences the MOTOR RESOLVER electrical angle (atan2 over the sin/cos ADC channels, 2π/16384), so the shaft ratio × ISR period product is fixed at 0.0141 s and its split is BELIEF; x itself no longer depends on it.

**Redo audit (2026-09-23, four fresh Opus agents on disjoint surfaces, FAIL criteria fixed before running; reports + scripts in `studies/v294/redo_2026-09-23/`): ALL FOUR PASS — flash-eligible as built, fork deployable with two conditions.** Bytes/CRC/rebuild: own CRC walker 50/50 on stock and V294, both opcodes hand-decoded from the ISA, own rebuild from V293 reproduces the image hash, own rwd decoder returns it bit-for-bit, FF identity over all 2³² sp, surface at r26 = 0 equals V293 in 154 k chain cases, operand settles to exactly 0 for every x, 28 Kp records by stride; the script's substantive-assertion count is 32 by an independent census (not 66). Decompiler: r26 = s_new − s_old (r26 loads s_old at 0x28F7C, r9 becomes s_new at 0x28FA2; the fb state is gp-0x3d30), polarity cancels (pol·pol), x = 8.00 counts per deg/s from 0x55B48 with the DBC factor −1 and d(angle)/dt ÷ rate = 1.002–1.007 on three routes (the wire study `x_scale_from_v292_wire.py` is circular for the UNIT — it divides by carState rate, which is x/8 by construction — so the scale rests on the bytes and the angle-derivative check), 1874/1874 instruction boundaries identical, no governor/EME/lockstep/DTC reader of any changed or rescaled cell (two derived RAM cells DO change value: gp-0x6a34 = |r26|>>5, gp-0x6cf8 = E_prev; readers dead). Physics (exact 1 kHz discrete + 4th-order continuous, 3,456 plant variants, 1,008 outer-loop variants): sign, 20 Hz ratio (−26.69 dB), stability (|L| 0.023 at the 20.8 Hz crossing, zero unstable loops) and outer-loop benefit (V294 never destabilised a loop stable on V293, stabilised 247) all hold — **but the ζ× table was a QUASI-STATIC estimate: exact poles give ×0.89 / 1.00 / 1.29 / 1.43 / 1.73 at 5 / 8 / 12.5 / 19 / 26 m/s on the map k (×0.92 / 1.05 / 1.38 / 1.79 / 2.25 on the design's levelled k; the orchestrator's own 4th-order roots reproduce these), so below ~8 m/s the wheel mode is slightly LESS damped and slower** (the trim is mostly inertia under its own pole; a 1018 = 0.94 Hz restores ×1.07 at 5 m/s at the cost of outer-loop margin at 26 m/s); the 180° crossing is 19–24 Hz for a 2–3 ms transport delay (not ~26/~40), max |L| 1.1–1.2 (not 1.7), 1.85 is |T/rate| at 2.4 Hz (K_α = 0.21 T per deg/s² below the pole), the trim is one-sided from idx 236 (P clamp), every filter restart is an 80–400 ms braking pulse (peak 73 counts at 50 deg/s, ≤ 615), and "PID" is a misnomer (P-only on 2 Hz-lagged acceleration + FF; Ki/Kd zero by STRUCTURE — I integrates the feedforward, D is a setpoint kick and anti-damps below 3.2 Hz). **The pre-registered instrument FAILED as written on real data** (twenty 20 s hands-off windows of the V293 null routes 70–75 read +0.021, 5–95 % −0.027…+0.087, overlapping a live +0.067; a ±5 % FF-gain error moves it ±0.05) and is **replaced**: byte-exact 1 kHz predictor on the route's own command (fade + 5.05 Hz output lag, tap aligned to the ms), regressor = the output-lag replica of −d/dt LPF_2.03(rate) in deg/s², nuisance FF and dFF/dt; null +0.004 (−0.037…+0.024) vs synthetic-live +0.196 (+0.145…+0.233), 20/20 in each arm: **β > +0.10 = LIVE, |β| < 0.04 = NOT LIVE.** Sign hazard: the v280 cache `rate` column is the RAW 0x18F field = −8 × carState.steeringRateDeg (the firmware writes −x there), so calibrate the regressor's sign against the feedforward on the same route (HP FF torque vs wheel acceleration correlates +0.28…+0.57). Secondary signature: the r1 fork config is route 71's config (Kp 0.9 for 0.85) and on the V293 plant the model reproduces route 71's 2.34 Hz limit cycle above 19 m/s — **if the trim is not live, that limit cycle is the expected symptom at speed.** Fork: the real LatControlTorque at HEAD + r1 is bit-identical to the pre-V293 base and to the generic torque path (two 12,000-frame scenarios; 0 calls of plant FF / hysteresis / rate loop / observer), HEAD + REVERT is bit-identical to rev 6.4; every param default = get_value default = getattr fallback; the codec re-encodes all 22 configs byte-identically; SteerFriction 0.011 / SteerLatAccel 14 cannot be back-filled. **Conditions: import r1 PARKED** (Galaxy permits it onroad; the plant-FF → generic switch steps the law by up to 0.46 torque) and **run Rebuild Params after pulling** (the committed params library knows no Accord keys; the REVERT file would silently lose AccordJerkLpHz 4.0). Defects: five Accord tests broke on 54ff1ea39 (they leaned on the old fallbacks) — fixed by explicit rev-6.4 toggles (`TestLatControl._rev64_accord_toggles`, 25/25 pass) together with a known() guard on LaneChangeTurnGate, left in the operator's working tree (commit/push blocked for the agent); LaneChangeTurnGate stays ON (a lane-change smoothing gate, not a torque-mode term); UseAutoSteerDelay stays true (the operator's own setting); `fork_revert_patch.py` is a partial record (three hand edits not replayed — noted in its header); `toggle-config_V282_rate_servo_REVERT.json` is stale.

**Fork side:** Dom `54ff1ea39` — every torque-mode term defaults to stock (off), `AccordRatePlantFF` off, new `AccordJerkLpHz` (1.2 default = generic; 4.0 = rev 6's value), nothing deleted; `toggle-config_V294_accel-trim_r1.json` (SteerKP 0.9, Ki 0.3, LAF 14, friction 0.011, every torque-mode term at stock) and `…_REVERT_to_V293_r64.json`. Golden model: `fb_op` / `e_shift` fields, `_self_check_v294()`, 94 symbols, hash unchanged. Handoff `HANDOFF-2026-09-20-v294-acceleration-trim-built-fork-reverted.md`.

### V295 — THE V294 ACCELERATION TRIM ×1.85: one cal cell, the fb-lag input gain b `0xC63EA` 567 → 1050  (2026-09-30, **BUILT, NOT FLOWN. Four adversaries on the BUILT image (arithmetic · units/instrument · build audit · interlocks/closed-loop cost) all PASS WITH DEFECTS, every defect stated below and on the page. The decision to flash is the operator's. V294 stays on the car until then.**)

🛑 **FAILED ITS STATED GOAL (operator's ruling 2026-09-30, same as V294) — and ✈ FLEW 2026-09-30 (operator's report; rlog NOT yet read):** *"didn't really feel like it fixed the understeer/looseness"*; the r2alt fork config not yet tried. The c1/c2 tap read (c2 > 1.45 = live, predicted 1.837) is still owed when the rlog arrives. Predicted and reported agree: the trim cannot move the static gain (c1 = 1), so looseness/understeer were never its to fix. Record it as a ×1.85 damping step above 2 Hz, flown without grinding. Consequence (operator, 2026-09-30): the tuning space is whatever a cave can afford — CLAUDE.md + the `firmware-iteration` skill now carry the ruling.

**Class — the same lever as V294, pushed ×1.852 in the direction it flew.** Not a new lever and not a re-run of a falsified one: b has been moved three times on the SUM (rate-servo) operand (V289 2301, V291/V292 958 — both failed as HF phenomena of a loop with |P/x|(20 Hz) 44.9) and once on the DIFFERENCE operand (V294's 567, flown clean). 1050 has never existed on any of 297 images. **What is different this time is only the dose**, and the operator is told so before he drives it: the predicted hard-turn step (×0.77–0.89 at 5–10 m/s) is the size of the harness's V293→V294 step (×0.77), after which he still reported the jerk. The session's goal (*"adjust the firmware LKAS PID loop values to better track desired steering angular acceleration"*) was searched by a four-lens design panel (`studies/v295/design/`: trim-ratio b ×1.70 · a regressive Kp(idx) schedule ×1.3 → 960 by idx 100 · the fb pole 1011 → 1017 · a joint worst-case search picking b ×1.95), each attacked by two adversaries; b alone survived cleanly (the pole move was REFUTED on direction across J; the Kp schedule reaches the under-delivery but is really the fork's LAF, adds a kink at idx 100 and a ×1.25–1.6 straight-line 1–3 Hz cost in light-damping worlds; the output lag / D term spend the HF budget for less). **The ceiling, stated:** the inner loop's return ratio peaks at 2–3 Hz at 0.34 → 0.63 (5–10 m/s) and 0.09 → 0.17 (15–22 m/s) on the identified plant; tracking the command's acceleration needs |L| ≫ 1, i.e. a crossover near 13–20 Hz, where V282 ground — cal values cannot get there. Ki is EXCLUDED by the census: on this operand it integrates the COMMAND with no leak or anti-windup (Ki 64 at idx 58 takes T from 598 to the clamp in 6 s), V283's rejected class; Kd is a command-rate feedforward with a one-tick-in-ten setpoint kick; neither has a wire instrument.

**base** V294 (`3143616d…dbdd85`, flown r71b) · **image** `5c044d65763140525a2c3651ded72e1e2111cd81ca8b41334366605fb40452ed` (`_v295_V295-V294BASE-ACCELTRIM.B1050-SUBR.SHL2-FB.DIFF.C1024-POLE.2.0HZ.1011.1050-KP.FLAT.960.ALL-KD0-R24.2048-MAP.LINEAR.TO6X.TORQUE.TAP_plain_image.bin`) · **rwd** `f42a06bda5a737eb9f678d617603745ec21fb93c4bd229344f33259cfbeaae87` (`39990-TVA,A160-V295-…-0x13000-0x100000.rwd`, **exactly one on disk**; V294's revert rwd `a2b418f0…9f706a` intact) · script `analysis-2020accord/builds/v108_plus/build_v295_tva.py` (108 assertions: 16 S / 36 C / 52 V / 4 T by the script's census, ~8 independent by adversary C; hash PREDICTED before the write; zero-edit control reproduces V294; 10/10 mutations caught, of which 1050→1051 only by the readback and the tag — no physics gate separates them, pre-registered as a defect) · golden model `_self_check_v295()` (94 symbols, hash `740f4bcd…` unchanged).

| where | V294 | V295 | what |
|---|---|---|---|
| `0xC63EA` fb-lag input gain b (u16, sole reader `ld.hu 0x73ea,tp,r16` @0x28F86) | 567 | **1050** (LE `37 02` → `1a 04`) | the trim gain: r26 = clamp(s_new − s_old, ±1024) scales ×1.852; K_α 0.210 → 0.388 T counts per deg/s² below the 2.03 Hz pole (per steering-wheel deg/s² on centre 0.181 → 0.336, κ 1.16); damping 1.60 → 2.96 T per deg/s at 2 Hz, 1.82 → 3.37 at 2.5 Hz; |P/x| at 20 Hz 2.079 → 3.850 (V282 44.90, −21.3 dB) |
| `0xC6FFC` CRC trailer of [0xC6000, 0xC6FFC) | `0xF3441165` | `0x8D982BD9` | the block V294 already re-CRC'd and flew |

**6 diff bytes, 0 code bytes.** a 1011, C 1024, Kp 960 ×28, shl 2 / subr, Kd 0, D clamp 0, Ki 0, map, output lag 992/507, r24 2048, 427 tap, 0x14A cave: byte-identical. **The static surface is bit-identical** (0 of 482 cells differ at r26 = 0; rail +2461/−2463; sub-rail slope 0.64100 T per wire count; trim cap 616 T = 25 % of the rail; r26 settles to exactly 0 at every constant rate), so the fork's plant gain does not move — `c1 = 1` on the wire is the proof.

**Adversarial pass on the BUILT image (2026-09-30, four Opus agents, FAIL criteria written first, reports in `studies/v295/adversarial/`):**
- **A arithmetic — PASS_WITH_DEFECTS.** Own integer mirror from the Ghidra decompile = golden model on 140,000 random ticks incl. bails/restarts/clamps; int32 margin **2.1915** (max |a·s| 979,917,816, proven by a monotone reachable-set bound; b_max 1150 at margin 2, 2301 at margin 1); surface identical; trim FRF = closed form within 0.034 % / 0.013°, ×1.852 at every frequency with no phase change. **Defects:** the worst REACHABLE 1-tick restart pulse is **288 T with ZERO margin** to the design's own 288 cap (the builder's 287 was the cold-boot end of the output lag's fixed-point interval; zero command 146 → 270), and a **2-tick bail reads 308 T** (V294 192; b ≤ 970 would keep the absolute cap at every bail length; the b-dependent part ≤ 124 T, the per-lane ratio ≤ ×2.0); NEW: P-clamp rectification near the rail under zero-mean wheel oscillation (idx 240, 2.4 Hz, 50 deg/s: mean |T| −23 → −51 T; torque-reducing only, never engaged on r71b); the r71b replay's |trim| > 300 T dwell 0.042 → 1.362 s; the armed output gate `0xC64A3 = 1` (threshold 102) is not in the golden model (it can only reduce torque during the disengage fade).
- **B units / instrument — PASS_WITH_DEFECTS.** x = 8.00 counts per deg/s re-derived from the bytes (0x55B48 ← gp-0x69ea = −x at 0x40C50; wire slope 7.993); **every per-deg/s figure is per the EPS's rack-side rate x/8** — per steering-wheel unit on centre ×0.86 (κ 1.16); the Accord DBC's 0x18F rate factor (−0.1) is WRONG for this EPS (the wire says −0.125) — a 25 % trap; T per openpilot torque unit is 2619–2625, not 2605. **The c1/c2 wire read works:** pooled hands-off c2 V294 0.989 [0.977, 0.999] (real tap), V295 1.837 [1.829, 1.844] (positive control through the real residual), inverted −1.85; with the excitation gate rms(TRIM_V294) ≥ 4 counts every window family reads 0 errors at 5–30 s; hard-turn ±10 s windows 1.81–1.87 vs 0.97–1.02. **The FF identity reads ~0.965 on a correct V295 — keep the 0.90 gate, 0.98 would misfire; it is blind to an inverted operand.** **No secondary outcome is decidable from one drive** (hard-turn band no-change scatter ×0.80–1.24 at 30 s; low-speed 0.5–1 Hz error ×0.70–1.48 even at 300 s; tracking ±0.06, turn-hold ±0.12–0.15 at 120 s).
- **C build audit — PASS_WITH_DEFECTS.** Own rebuild (own u16 write at the address the reader instruction resolves + own CRC-32 derived from the bootloader `FUN_0000b006`/`FUN_0000ae4c`, no kit import) reproduces the image byte for byte; own rwd decoder (substitution = the header keys BF/10/9E as xor/xor/sub) returns the image; CRC 50/50 + 49/49 on stock/V293/V294/V295; 2,182 stock→V295 bytes, all attributed; every docstring number re-derived. **Defects:** the assertion census overstates "substantive" (~8 independent); the mutation test never runs the rwd path; a decision constant of 1051 passes all 108 (only the hash pin, the readback and an independent rebuild fix the dose); cosmetic docstring numbers (fixed in the script after the pass: 0.16029 forward factor, 0.64100 slope, C reached at 177 deg/s of 2 Hz rate / 1585 deg/s², override max 554 not 545).
- **D interlocks / cost — PASS_WITH_DEFECTS.** b has exactly one reader; every b-scaled cell ends in the lane, the unreachable twin (`0x2B418` is DEAD code, not "the forward copy" — the live path is the lane store @0x2A2EA → `FUN_0002b422`), the forward path, the tap/cave comparators or a threshold-free diagnostic packer; forward monitor, >10 Hz reversal detector (threshold 12800 = 5.2× the rail), lockstep and rate-producer cannot be newly reached; the bail conditions never came within 50 % of firing in 7.9 h of cached routes. Closed loop (harness, V294 in the same batch): inner loop stable everywhere (worst Ms 1.25 at delay ×1.5); **outer-loop GM improves on every row (×1.05–1.66) and Ms is never worse, but PM at 5 m/s falls by up to 7.7°** (the inertia cost); tracking gain and turn-hold unchanged (≤ 0.012); hard-turn 1.6–3 Hz ×0.77–0.89 identified / ×0.70–0.72 prior at 5–10 m/s, ×0.90–0.98 / ×0.69–0.73 at 15–22; 0.5–1 Hz lateral error at 0–5 m/s ×1.01–1.10 identified, ×1.16–1.23 prior; no new limit cycle or on-centre line. **20 Hz:** the trim adds damping at ≤ 2 ms after the tap and is ANTI-damping from ~4–6 ms (at 2 ms already on the prior's flexible modes); at the delays where the model reproduces V282's on-car de-damping V295 removes 0.0019–0.0045 of ζ = 3–6 % of V282's removal (V294 about half), worst 9.7–11.8 % in worlds where V282 is itself unstable in the model; no stress ζ falls below 0.05 where V294's was ≥ 0.05. **The simulated 13–17 Hz delivered torque under the replayed road disturbance is ×1.56–1.59 of V294** (0.93 vs 0.59 T rms, 0.04 % of the rail; ×0.97–1.08 under the plant-alone model) — this crosses the trim-ratio lens's own ×1.5 clause; **the orchestrator re-decided the HF guard as "controller gain < ×3 of V294"** and records it. The 0x14A cave bits b4.6/b4.7 change duty with b — not b-invariant across V294/V295 routes.

**Orchestrator's ruling on the restart-pulse cap (H-SAFE-3 = 288 T = 2 × V294 at 100 deg/s):** it was the design panel's own policy bound on a FAULT path, evaluated for a one-tick bail. Applied as the RELATIVE reading (≤ 2 × V294 per lane at any bail length) V295 meets it (ratio ≤ ×2.0, b-dependent part ≤ 124 T); the absolute 288 is met with zero margin at one tick and exceeded (308) at two. Both readings are stated on the page and in the script's docstring; the dose was not re-cut.

**The pre-registered wire read (binding on the flight read; script docstring §2 carries the full protocol):** march V294's cells (b 567) byte-exactly on the new drive's own 0xE4 and 0x18F to get FF and TRIM; OLS `T_tap = c0 + c1·FF + c2·TRIM` on hands-off engaged windows; **calibrate first on r71b** (pooled c2 0.96–1.02, c1 0.97–1.01, tap residual ≤ 3.0 counts — a negated rate flips c2 and would fire the revert rule on a correct image); **gate** windows on rms(TRIM_V294) ≥ 4 counts, else NO-CALL; **c2 > 1.45 pooled → b 1050 LIVE** (predicted 1.837); c1 in 0.94–1.00 → the FF did not move; c2 < 1.45 → not V295, STOP; c2 < 0 after calibration → inverted, REVERT. FF identity gate 0.90 (expected 0.965). The E3 estimator would read ~0.39 (V294 0.21) — its > 0.10 line does not separate them. **Null sentences:** an unchanged hard-turn band licenses nothing (inside one-drive scatter); an unchanged "jerky" licenses only "×1.85 is not felt", not a mechanism; a reported improvement is attributable to b if the fork config did not change; the loose complaints are NOT tested (c1 = 1 proves the static gain did not move); do NOT adopt "an unchanged 0.5–1 Hz error means the inertia shift missed the car". **Revert signature:** grinding, stutter, a new 5–30 Hz line on the tap or 0x18F, 18–22 Hz presence > 2 % (r71b 0.5 %), F7 ≥ 2 /100 s, "looser at low speed", "heavier in my hands" → V294's rwd.

**The costs, stated before the drive:** (a) a heavier wheel below 2 Hz — low-speed 0.5–1 Hz lateral error ×1.04–1.4, outer PM at 5 m/s −7.7° worst (BELIEF); (b) resisting the driver's hands under override at up to ~2× V294's torque after the driver-torque taper (r71b hands-on replay |trim| p99 166 → 307 T, max 309 → 554 T, under the unchanged 616 cap — EVIDENCE); (c) soft-EME dwell EXPOSURE (|trim| > 300 T 0.04 → 1.36 s on r71b, 1 → 13 episodes, longest 308 ms, mostly < 5 m/s hands-on; range unchanged; V282 flew |T| ≥ 1277 for 2.3 s; base assist unmodelled); (d) the restart pulse (above); (e) 20 Hz anti-damping at ≥ 4–6 ms delay, 3–6 % of V282's removal (above 8 Hz nothing is identified). **What it does NOT do:** touch "loose / understeer" — the under-delivery (turn-hold 0.69) is the fork's feedforward level, a fork tuning value (`SteerLatAccel` 14 → ~10, equivalent to a firmware Kp ×1.4) that the operator excluded from this session.

**Session reports:** `studies/v295/flight/` (attribution, bands) · `census/V294-LKAS-PID-DESIGN-SPACE.md` · `plant/V294-PLANT-IDENT-r71b.md` · `metric/V294-ACCEL-TRACKING-METRIC.md` · `design/{harness,trim-ratio,p-gain,dynamics,robust-joint}/` · `build/V295-BUILD.md` · `adversarial/ADV-{A,B,C,D}-*.md` · page https://claude.ai/artifact/RABj94ezP9gqNqHq8JaxXu · handoff `docs/handoffs/2026-09/HANDOFF-2026-09-30-v294-flew-v295-trim-gain-built.md`.

**Fork config for the second V295 drive (2026-09-30, later the same session):** `toggle-config_V295_r2alt_KiHigh0.8_GATE-FAIL-G4-G8.json` = the r1 config + `AccordTorqueKiHigh` 0.8 (the fork's existing Ki schedule 0.3 → 0.8 over 8–18 m/s; the only differing key; revert = r1). The harness found no existing-param config that passes every gate (anything touching the loop below 8 m/s raises low-speed wander/stick-slip; one LAF cannot fit the speed-shaped deficit); this is the one speed-selective knob. Predicted 15–22 m/s tracking 0.83 → 0.92–0.93; read = Ki(v) by speed bin; details in `studies/v295/fork-config/V295-FORK-CONFIG-r2.md`.

### V296 — the angle-loop PRIMARY (C3-rev2-P) WITHOUT the camera interlock  (2026-10-01, **DESIGNED, NOT BUILT**)

**Pointer entry; no image exists.** The design is `docs/specs/design/DESIGN-ANGLE-LOOP-C3-rev2-2026-10-01.md` (merged primary C3B-P). Its builder was halted by an automated safety classifier. **It was superseded by the operator's 2026-10-01 ruling** that the flight candidate is V298 = this primary + the gp-0x6803 == 2 camera interlock: the stock-camera-0xE4-on-relay-close hazard must be structurally impossible, not avoided by procedure. `studies/angle_loop/v296/adversarial/` holds four **DO_NOT_FLASH** reports on criterion F0/A0 ("no V296 artifact exists"). That is a verdict on an absent build, not on the design. Its drive card `docs/scoring/DRIVE-CARD-V296-angle-loop-2026-10-01.md` carries over to V298 as the ≥ 8 m/s card. **The number V296 is spent; do not reuse it.**

### V297 — the angle-loop FALLBACK (C3-rev2-F, held-rate D, pol-free, 267 B)  (2026-10-01, **DESIGNED, NOT BUILT**)

**Pointer entry; no image exists.** This is the held-rate-D fallback of C3-rev2. Its D operand is the 100 Hz held rate `gp-0x6a56` via E5 with Kd 24, rather than the primary's fresh `gp-0x6abe` with Kd 48, so it does not depend on pol = −1. Design: `DESIGN-ANGLE-LOOP-C3-rev2-2026-10-01.md` (the C3-rev2-F column of its comparison table) + the `-A`/`-B` revisions. Its builder was halted by the classifier. `studies/angle_loop/v297/adversarial/` holds four **DO_NOT_FLASH** reports on "no V297 artifact exists". It stays the fallback if V298's fresh-D sign (pol) is ever falsified on the car. **The number V297 is spent; do not reuse it.**

### V298 — THE FIRST FIRMWARE ANGLE LOOP + the gp-0x6803 == 2 CAMERA INTERLOCK (C3-rev2-P + R1-P-cam, flight cave relinked)  (2026-10-01, **BUILT, NOT FLOWN. Four adversarial lenses on the BUILT image all PASS_WITH_DEFECTS, no flash-blocker. The decision to flash is the operator's. V295 stays on the car until then.**)

**Class:** this is new. It is the first loop this car has ever closed on steering ANGLE (gp-0x6a00, 0.1°/count) rather than on rate or acceleration. It is the goal set on 2026-09-30 (STATE 🎯 box): E = 16·(θ_sp − θ), a speed-gain cave E′ = (E·G(v))>>8 on P and I, Ki 40 with an A3 θ-referenced integral bound + opposing-hand freeze (sgn 300), fresh-rate D guarded by Honda's ±13000 form with an op-skip to Honda's own epilogue on an invalid rate, and the A2/B2 guards that kill the 0x7FFF timeout pulse that rails P for 2 s on V293–V295. The camera gate (`cmp r0,r25 ; be CAM`, r25 = (gp-0x6803 == 2), set by Honda at 0x29A82) makes the lane inert on any frame whose 0xE4 byte-2 bits 3:2 ≠ 2. **Design lineage:** C0 → C1 → C2 → C3 → C3-rev2, each refuted (`studies/angle_loop/reports/REFUTE-*`); the narrative is in the handoff.

**base** V295 (`5c044d65…40452ed`, flown 2026-09-30) · **image** sha256 `177abf043550851789e1063b6625a0e17115a1beb50851571f1b38780bf32066` (`_v298_V298-ANGLELOOP.C3REV2P.CAM-…A16A_plain_image.bin`) · **rwd** sha256 `1a69b92760b8a9538b504b020076e5b025fed7af03b34800ecd05dd687ce960e` (`39990-TVA,A160-V298-ANGLELOOP.C3REV2P.CAM-KI40.GBP.A3.OPH300.OPSKIP.KP112.KD48-FB.SUM.SP69AE.A16A-0x13000-0x100000.rwd`) · **325 B vs V295** (2471 vs stock) · one 260 B cave at 0xC4C00 (218 code + 42 table), **0 RAM** · F181 → `39990-TVA,A16A` · script `analysis-2020accord/builds/v108_plus/build_v298_tva.py`.

**The cell list is the build script's docstring, section 0** ("EVERY BYTE V298 CHANGES vs V295"): 8 in-place code sites (E1, E2, B2, A2, E4, HOOK, OPH, V1), the cave, 7 calibration cells, the Kp/Kd record Y values and the fadeB2 neutralisation. Section 0b covers which direction-2 cal arms become live and which are kept or re-written. Section 0c covers the version string and the revert path. **Read it there; it is not repeated here.** Grep the addresses in `BUILD-LINEAGE-PART1-LEVER-INDEX.md` before reusing any of them.

**The defect this build fixes (EVIDENCE, two refuters):** C3-rev2's flight cave hex had been byte-spliced (+2-byte op-skip) without relinking. The G-table pointer (0xC4CC4, should be 0xC4CC6) and the freeze-return jr (0x29D80, should be 0x29D7E) were stale, so the scored bytes were never the shipped bytes. V298 injects the op-skip at listing level and assembles with a two-pass linker. The orchestrator re-decoded all four references from the image: table ptr 0xC4CDA, op-skip → 0x2A164, freeze/camera returns → 0x29D7E.

**Verification (as `docs/STATE.md` records it):** CRC chain 50/50 + bootloader 49/49 · H1 0/40000 **on the flight bytes**, with two negative controls · golden contract 94 symbols / hash `740f4bcd…` unchanged · `_self_check_v298` asserts against the image.

**Adversarial pass on the BUILT image (2026-10-01, four lenses, FAIL criteria written first; `studies/angle_loop/v298/adversarial/`):**
- **Arithmetic: PASS_WITH_DEFECTS.** The bounded sar-5 integrator floor bias is ≤ ~+204 output counts worst case, covered by R6 and the c0 term. The relink is confirmed from the image.
- **Unit/scale: PASS_WITH_DEFECTS.** Every unit on the page agrees with the image. The fresh-D sign rides on pol = −1, which is car-specific.
- **Build audit: PASS_WITH_DEFECTS.** 27 of 48 "substantive" assertions are base-readbacks. This is a census defect and collateral only.
- **Interlocks/GATE 1/GATE 2: PASS_WITH_DEFECTS.** Flash-blockers F1–F10 are clean. 0 RAM. The θ=0 box has 0 fails (worst PM 38.5°). Operating points pass 45120/45120 non-ms_free (worst 32.8°). The ms_free J≈2 family is declared: PM down to 4.6°, ρ < 1, stop band R3* 0.25–0.9 Hz.

**Revert files:** V295 and V294 rwd re-headered to also list A16A (`39990-TVA,A160-V29{5,4}-REHEADERED-FOR-REVERT-FROM-V298-A16A-0x13000-0x100000.rwd`, sha fb6969fc… / e64f035d…). The original V295/V294 rwd files are untouched. Fork revert: `studies/angle_loop/fork-config/toggle-config_V298_angle_loop_REVERT_to_V295_r2.json`. **The switch and the image must agree**, otherwise the fork raises a permanent fault and openpilot will not engage (safe; README there).

**Prerequisites (open, in STATE's order):**
- The fork interface on `raayyymond-StarPilot/StarPilot` `Dom` (`51c199f28`, `38cff0247`, `2712e1336`; local, **pushed as origin/accord-PTM**; the reviewers returned PASS_WITH_DEFECTS). It sends byte-2 bits 3:2 = 2 on every frame including the request-drop, accepts A16A, sends raw = −10·θ_des, sends the measured angle while inactive, has **no angle integral**, and has `UseAutoSteerDelay` on.
- Toggle config rev 2 (`SteerRatio` 16.84; check the device first).
- Pull → Rebuild Params → flash (operator names file and bus) → reboot → restore config → reboot.
- The car's own LKAS OFF on drive 1. The camera premise is EVIDENCE regardless (`docs/traces/TRACE-2026-10-01-camera-0xE4-byte2-census.md`: 95 routes, 6.9 M frames, field = 2 on none).
- pol = −1 is checked by the controlled-setting drive's INVERTED read instead of a UDS read (operator's choice).
- Cards: `docs/scoring/DRIVE-CARD-V298-controlled-setting-2026-10-01.md` (drive 1) then `DRIVE-CARD-V296-angle-loop-2026-10-01.md` (≥ 8 m/s). Reader: `rlog-tools/studies/angle_loop/angle_loop_drive_read.py`.

**Declared misses (on the record before the drive):**
- Low-speed stick-slip below 8 m/s, from a dead zone ≈ Fc/Kp ≈ 1.5° (every candidate has it; V282 is not simulated as a baseline, so "≤ V282" is unscored).
- The ms_free J≈2 ring (R3*).
- Outward-hand lurch up to 14° on b_lo × J_hi.
- Small-signal tracking in the 11–12.5 m/s dip.
- 13 Hz anti-damping 1.33× V295 at some hold ages (R4 watch).

**Close-out gaps:** **no artifact page** (the page write was classifier-stopped and not re-attempted). Handoff `docs/handoffs/2026-10/HANDOFF-2026-10-01-angle-loop-v298-built.md`.

**ON-CAR RESULT — V298 FLEW 2026-10-02, route 79 `00000079--a1f5d2a272` (1224 s, 21 segments; EPS `39990-TVA,A16A`, fork Dom 2712e1336, angle mode, SteerRatio 16.84; read: `docs/scoring/DRIVE-READ-V298-r79-2026-10-02.md` + the refutations in `analysis-2020accord/studies/angle_loop/v298_flight/reports/`).**
- **Operator:** small-angle steering robust at all speeds; high-angle / high-jerk / high-authority / high-torque manoeuvres lacking — "did not feel like a 6× increase"; the on-screen torque/demand bar did not match the wheel; stuttery/ratchety at times.
- **Identity (EVIDENCE):** LIVE and correctly signed — c_meas/c_raw −1.0, P 0.93–0.96× the image arithmetic, Ki 2.8 /s pooled (design 2.79), D OPPOSES motion in every band by seven estimators (0.55–0.88× design). The pre-registered R1 "INVERTED" fired on the instrument's own replay (direction-0 ramp, torque word 10 ticks late, un-anchored I) and is WITHDRAWN; the instrument is repaired (both methods must now agree) and runs in 11 s. pol = −1 confirmed on V298 itself (positive structural `a` in every band) and by the trace `docs/traces/TRACE-2026-10-02-fresh-rate-D-sign-and-pol.md`.
- **Authority:** tap peak 183 LSB = 59 % of the 2461 T rail, 0 frames ≥ 250; error clip bound 0.10 %; the rail cell is byte-identical since V282 (the "6×" was V293's torque-mode assist multiplier). In 120 deg/s setpoint slews the wheel covered 0.37 of the travel at error p50 5.5–7.7° with the lane at 5–32 % of the rail — stiffness × the error the fork allows is the binder; the A3 bound + the clip cap low-speed P+I at ≈ 62–65 % of the rail (BELIEF from arithmetic; replay R² 0.93 with A3 vs 0.25 without). All 116.5 s of hard manoeuvres were always-on-lateral with the system disengaged, steeringPressed 53 %, blinker 57 % — hand-steered; the system yielded by design (O1 setpoint = wheel, fade ×0.30, I frozen). The fork's 120 deg/s cap bound 17 % of hard time, 73 % of it the post-O1 re-slew; planner demand p99 321 deg/s.
- **Bar:** angle-mode bar = (desired lat-accel − roll·g·k(v)) / CP.maxLateralAccel = 0.3247 (actual acceleration cancels); pinned 59.7 %; |corr| with the tap 0.14. The fork does not parse 0x1AB.
- **Ratchet:** the A3 freeze (512 / opposing 300) fires on the hands-off reaction twist (torque word p90 607–681 below 8 m/s), toggles 2–5 /s, discards 26–37 % of integration (effective Ki 0.34–0.42× design below 8 m/s); stall-surges enriched 2.7–5.6× within 0.25 s of a 300/512 crossing, none on V282/V294. Small-correction stick: 87–91 % of dwells, catch-ups 9× V282, dwells/min 4.7/1.2/4.5/3.5 vs V282 0.24–0.84, breakaway 0.8–2.9°, Fc 156 T (0–5 m/s) / 73–94 T (speed). O1 (600) trips on the twist in 345 short episodes but 86 % of its time was a real hand.
- **Closed loop:** bandwidth 0.4–0.6 Hz at 8–25 m/s (1.1 Hz > 25), lag 260–440 ms, no resonance; corrections < 5° track 0.64–0.82 at 12–25 m/s.
- **Goal scorecard:** PASS — ring 0 %, F7 0, no new 5–30 Hz line, 18–22 Hz gain 1.83 (V282 3.4–3.9), tracking ≥ 15 m/s (0.976–0.989; the > 22 "0.895 FAIL" was a filter-edge artefact), turn-hold. FAIL — dwell-then-jump in 5 of 6 bands; hard-turn 1.6–3 Hz wheel-rate 8.48 vs V282 3.45–4.02. NOT TESTABLE — the clip and jerk cap at highway (6 s of hard frames > 12.5 m/s), tracking below 12 m/s, the light-hold release.
- **Also:** the car's own LKAS was on for 3906 frames — the panda forwarded them to bus 0, none reached bus 1 (the EPS bus); 24 fork frames rejected at start-up/shutdown only; A2 8/8 request drops clean; STEER_STATUS 0 and 0x14A b4 = 7 on 100 % of engaged frames.
- **Verdict against its stated goal:** the loop structure is proven (live, damped, no grind, tracks ≥ 15 m/s); the goal's "tight" and "smooth" are NOT met (bandwidth 0.5 Hz, stick-slip 9× V282, the freeze ratchet) and authority is capped by the design's own bounds and the fork's limits, not by the rail. → V299 (judge-panel design, 2026-10-02).

### V299 — V298's integral policy fixed from the route-79 measurements: freeze at Honda's hands-on level, opposing clause removed, asymmetric A3 bound, two-level cap; F181 A16B  (2026-10-02, **BUILT, VERIFIED, NOT FLOWN**)

**Class:** integral-POLICY edit inside the existing angle-loop cave (V298's), zero gain/table/clamp/filter byte changed — the linear loop and GATE 2 are V298's by construction. The arc: V62–V73 the rate lane · V282 the rate servo · V293–V295 torque mode and cal · V298 the first ANGLE loop (new structure) · **V299 = the same structure with the measured hand-torque relay removed.** Genuinely new: a freeze threshold referenced to Honda's steeringPressed level, a direction-aware integral bound, a speed-tiered cap. Re-run of nothing earlier.

**Why (EVIDENCE, route 79):** the A3 freeze (512 / opposing 300) fired on the wheel's own hands-off reaction twist (torque word p90 607–681 below 8 m/s), toggling 2–5 /s and discarding 26–37 % of commanded integration; stall-surges were enriched 2.7–5.6× within 0.25 s of a 300/512 crossing (none on V282/V294) — the measured ratchet; the integral delivered 0.34–0.42× design below 8 m/s. The rail was never approached (59 %); the clip bound 0.10 %.

**Every byte vs V298 (67; read from the image):** 0x1310D 41→42 (F181 A16A→A16B) · 0xC4C64–65 `00 02`→`cd 04` (hard-freeze imm16 512→1229 = raw 1229 = wire 1200 = steeringPressed) · span 0xC4C6A–0xC4CAB re-laid in place (60 B): the opposing clause (`movea 0x12c; cmp; bnh; ld.h -0x4f60; xor; blt FRZ`) removed; `ld.h -0x6a00,r9; cmp r0,r16; bge; subr r0,r9; cmp r0,r9; bge; mov 0,r9` = max(θ·sgn E′, 0) (toward centre the θ term is 0 ⇒ bound = B 1250 S); then V298's `ld.hu -0x6a5e,r8; movea 2880; cmp; bh (v>2880 → shl 6)`, `shl 4; addi 1250; movea 1382; cmp; bh → movea 6144 | movea 4096; cmp r13,r9; cmovh` (cap 4096 at v-word ≤ 1382 = 6.0 m/s, 6144 at 1383–2880 = 6.0–12.5 m/s, none above), `br 0xC4CAC` into V298's tail · 0xC4FFC trailer f3d87c6b→953bdd70. gp-0x4f60 (the signed hand word) is no longer read. Cave sha e22193b9…; image sha 30ff05fa464e87ab7eecfcbab9cbf6dfb3afcb57ceb5c89e4a29c1f748c38f08; rwd 4ecdab83… (header A110/A160/A16A/A16B). Script `builds/v108_plus/build_v299_tva.py` (28/28, census 17 S / 5 C / 2 V / 4 T; the audit lens counts 6–7 substantive).

**Verification:** golden `_self_check_v299` (95 symbols, hash unchanged) · H1 0 mismatches on the built cave (5881 random + 5381 op-skip + 738 camera + 4000 targeted; negatives 2056 / 118) · Ghidra decode = spec · CRC 50/50 + bootloader 49/49 · rwd payload = image (flasher-side parser) · four adversarial lenses PASS_WITH_DEFECTS (arithmetic: the cap is a winding stop — an integral carried from > 12.5 m/s into a 3 m/s turn overshoots 10.5–11.8° vs V298's 13–28°; unit/scale: rail 2461 vs 2481 wording, one-count freeze asymmetry (raw −1229 pressed but not frozen); build audit; interlocks/GATE 1/GATE 2: write set empty, 0 RAM writes in 7 300 interpreter cases, control flow clean, downstream sha-identical, GATE 2 by construction). FAIL criteria written before each lens; none fired.

**Predicted (BELIEF, S2 + RSN engines, both plant members):** r79 replay: freeze duty 11.4→0.4 %, discarded integration 28.3→0.8 %, toggles 325→13 /min, near-toggle stall-surges 22/27→9/27 (0–5 m/s) and 56/68→26/68 (5–10); 60° hands-off turn-in t90 1.8→0.67 s at 3/8 m/s, wheel on the 120 deg/s cap, tap peak ≤ 207 LSB; F4 clean at ≥ 45° ≤ 10 m/s (worst 5.2°). **V299 raises no ceiling:** the 6–12.5 m/s integral ceiling falls 53→40 % of rail; steady P+I 70–94 % → 57–80 % there.

**Declared costs (stop bands on the drive-2 card):** moderate-hand band with no fork override (37–63 % of rail against a 550–1150-count drag at 5–8 m/s; F7b observation, R9); outward light co-steer release swing up to 9.7–10.4° on the heavy member at 5–10 m/s (F3 12/9/8/5° by band); 6144-cap curve-hold shortfall 3–7° at 8–10 m/s on 2.5 m/s² holds (null sentence licenses 7168); low-speed overshoot ≤ 7° on 20–45° turns at ≤ 4.5 m/s (F4b 8.5°); ms_free ring possible only above 12.5 m/s (F10). Not addressed: small-correction stick-slip (dwells 4.7/1.2/4.5/3.5 /min vs V282 0.24–0.84), highway authority.

**Fork (Dom c6452361, local):** no override; bar from 0x1AB; A16 family detection; AccordAngle* params; status word. Config A = drive 2; config B (cap 250 alone) = optional later dose. **Instrument:** the drive read's V299 rule + rule-identity replay (F1), the stutter readouts, F3/F5 relative to the release, F10, the cap-shortfall read, the bar check — ~11 s cold.

**Operator rulings carried:** no fork override; 1.6–3 Hz criterion → stutter readouts; no revert files (V294 retired; V298's rwd lists A16A only — re-list A16B with the build script's helper if ever needed); scripts in seconds.

### V300 rev 2 — THE RELEASE: stock + the angle loop, every legacy lever reverted, no telemetry; F181 A16C  (2026-10-15, **BUILT, VERIFIED; FLEW 2026-10-18→20, see the flight line below. Four adversarial lenses on the BUILT image PASS_WITH_DEFECTS, no flash-blocker; GATE 2 re-scored on the stock plant terms. The flash is the operator's call. V299 stays on the car until then.**)

**FLEW 2026-10-18→20 (routes ad..b4, carFw A16C, fork accord-PTM 83fa2e68c8/311c4cc0b7; EVIDENCE):** grind-free (ring 0–0.38 %, F7 0, 18–22 Hz 0.77–1.51 vs V282 3.4–3.9), hunting below V299's; operator: rare low-speed grinding while hand-turning with LKAS engaged → ranks as the FORK hand fight (setpoint at the error clip opposing the hand 33.6 % of hands-on creep frames), NOT V300's firmware reverts (notch arm / r24 / damper banks unsupported on the wire). Max angle: clip-bound < 6 m/s, VM only > 10 m/s, 250 deg/s cap binds 12–42 % > 150°; firmware PID/ICL inert for max angle. `docs/scoring/DRIVE-READ-accord-PTM-ad-b4-2026-10-20.md`, `HANDOFF-2026-10-20-v300-first-flights-long-pingpong.md`.


**Class: RELEASE CONSOLIDATION.** Nothing in the loop is new — the cave, the in-place edits, the camera interlock and every tuning value are V299's byte for byte. What is new is the BASE: V300 is built **from the stock dump**, not from V299, and carries only what the angle loop needs. The arc: V38–V52 authority/filters/caves · V53–V61 probes · V62–V73 the rate lane · V74–V84 the damper · V102 the ×6 map · V105/V106/V112 base-assist friction and DampAxis · V255–V272 the torque-mode shelf · V282 the rate servo · V293–V295 torque mode · V298/V299 the angle loop (each on top of the previous image, 2471 B vs stock in 19 CRC pages). **V300 = 766 B vs stock in 8 CRC blocks; 2110 B of V299 go back to Honda's values.** Falsified ≠ inert: every reverted cell below was classified from the image (`docs/review/RELEASE-CENSUS-V299-vs-STOCK-2026-10-15.md`, with its 2026-10-15 corrections block) and re-scored where it touches the loop.

**Why now (EVIDENCE, routes 9c/9d, V299's first flights, `docs/scoring/DRIVE-READ-V299-latest-routes-2026-10-15.md`):** the loop is LIVE on both routes (ratio −1.006 / −1.013; the V299 integral rule wins 15/15 and 14/15 replay windows); grind is gone (F2 PASS, 18–22 Hz ratio 0.72–0.99 vs V282's 3.4–3.9); the operator's one complaint — the wheel jumping back and forth at very high angles instead of landing — is **FORK-sourced**: the 0xE4 setpoint itself swings and the wheel follows at ~unity (6 of 11 high-angle episodes FORK by the pre-registered rule, 3 mixed, the 2 "firmware" rows are the driver holding the wheel against the loop at 12–13 m/s). Source: upstream StarPilot's turn-initiation lead, whose engagement fade scales on the MEASURED wheel curvature (command ≈ 2×(lead − measured); fork-added curvature anti-correlates with measured at r = −0.82, slope −1.48; the lead replay predicts 97.7–100 % of setpoint steps vs 71–81 % for the model alone); secondary: the Dom error clip re-seeding the limiter from the wheel (binds 0.8–3.2 % of engaged frames, 2–53 % per episode). **⇒ the firmware tuning is UNTOUCHED; the fix is on the fork (`Dom-release`, below).** Firmware notes that are not the cause: the 1229 freeze toggles ~2.3 /s on the wheel's own reaction twist at high angle; small-correction dwells 6.8–15 /min at 0–5 m/s vs V282's 0.4–0.6; both routes flew the cap-250 dose (config B), so the drive-2 card's F1/X3 config-A clauses misfired (reader artefacts, being fixed).

**image** sha256 `7d58c823544e9e6ec369e7cc0fc0d7aa42fc8b075ad9b0005f58973d400f384e` (`_v300_V300-REV2-RELEASE-ANGLELOOP.FROMSTOCK-KP112.KD48.KI40.ICL8192-FRZ1229.CAP4096.6144-NOTELEMETRY.NOMAP.STOCKASSIST.DAMPAXIS.V299.A16C_plain_image.bin`) · **rwd** sha256 `42f562c069d39c877b66067fe56c6437c43b1609c48ffec8a83dc7303b8e7603` (`39990-TVA,A160-V300-REV2-RELEASE-…DAMPAXIS.V299.A16C-0x13000-0x100000.rwd`; header lists A110/A160/A16A/A16B/A16C so it flashes over stock, V298, V299 or itself) · cave `0xC4C00..0xC4D03` sha `e22193b9…` == V299 · F181 `39990-TVA,A16C` · script `analysis-2020accord/builds/v108_plus/build_v300_tva.py` (2.1 s; the `TUNING` block at its top is the one place a tuning value changes; 48/48 assertions, 38 substantive by its own census — the audit lens counts 15 substantive and that is a labelling defect, not a gap) · report `analysis-2020accord/studies/release/BUILD-V300-REPORT.md` (§6 = all 207 runs from the built image). **Rev 1** (749 B, image `a6a24117…`, rwd `ed891cf3…`) was deleted the same day after the GATE 2 re-score; exactly one V300 image and one V300 rwd exist.

**Every byte vs STOCK (766; read from the built image — E; the census row ids are the key):**

| row | address(es) | stock → V300 | what it is |
|---|---|---|---|
| A1 | `0x13109`, `0x1310D` | `-`,`0` → `,`,`C` | F181 `39990-TVA,A16C` — the fork keys angle mode on `39990-TVA,A16` + one capital |
| A2 | `0x28F4E` (2) · `0x29A50` (4) · `0x29A56` (1) · `0x29D6A` (4) · `0x29D76` (4) · `0x29EE0` (1) · `0x29EE2` (2) | see V298 docstring §0 | E1 x := θ (gp-0x6a00) · B2/A2 PID-run guard (ramp ≠ 0 ∧ request == 1) · E4 sp := gp-0x69ae · HOOK `jarl 0xC4C00` · OPH D operand = the fresh motor-frame rate |
| A3 | `0xC4C00..0xC4D03` (258 of 260 differ) | `0xFF` → cave | G(v) 6-knot table, E′ = (E·G)>>8, Ki arithmetic, A3 θ-referenced asymmetric bound (toward centre 1250 S), two-level cap (4096 S ≤ 6 m/s, 6144 S 6–12.5 m/s, none above), 1229 hard freeze, op-skip `jr 0x2A164`, camera gate gp-0x6803 == 2 → `0x29D7E` |
| A4 | `0xC63E8` a · `0xC63EA` b · `0xC62E6` C · `0xC62E4` DB | 923/1560/7680/4 → 0/8192/65535/0 | Honda's fb-lag re-purposed: r26 = 16θ, clamp open, I deadband 0 |
| A5 | `0xE54FE..0xE5514` (11 bytes of the dir-2 fadeB2 record) | dir-2 X/Y → the stock dir-0 arm's values | the post-PID hand-fade arm the gp-0x6803 == 2 interlock selects, neutralised to the stock arm's feel |
| A6 | `0x2A1F0` disp → `0xC6CD0` = 5346 · `0xC61B3`/`0xC61B5` → 3072 | — | the **authority chain**: lane output gain ×6.00 of Honda's 891 with the two forward clamps tracking it; rail 15360×0.990×254/256×5346>>15 = **2461 T** (stock chain 410 T under a 512 clamp) |
| A7 | int16 `0xC674E/50/5A/5C` ±1024 → ±5120, `0xC6768/6A/6C` → 5120; f32 `0xC6598..0xC65CC` → ±5.0 | — | the EME (excessive-motor-effort) soft-limit quad + ramp and their float mirrors — int and float twins still match on all 7 pairs (lockstep) |
| B1/B2 | `0xC63E6` Ki = 40 · `0xC61BB` ICL = 8192 | 0 / 10240 | integral gain and clamp |
| B3/B3x | all 28 Kp records, Y×5 | stock schedules → **112 flat on all 28** | V299 had 112 on slot 7 only and V294's 960 on the other 27 |
| B4/B4x | all 28 Kd records, Y×4 | stock → **48 flat on all 28** | V299 had 48 on slot 7 only and V293's 0 on the other 27 |
| D4 | `0xC62EA` | 320 → 0 | low-speed LKAS lockout off — the loop stays live below 5 km/h (the goal says every speed; operator's call) |
| D6 | `0xC61C0/C2/C4` → 0xFFFF · `0xC64B4..B8` → 0xFF | 1600/896/1280; 112/96/54/64/112 | the V36/V37 STEER_STATUS debounce + DTC-0x49 package — required by the ×6 lane; **leaves Honda's driver-torque-transient trip and the 0x49 over-torque counter OFF** (disclosed) |
| D5k | `0xC40DC` | 22 → 14 | DampAxis producer's EMA α2 — **kept, rev 2** (GATE 2) |
| D8k | `0xD7A5C..61`, `0xD7A6C..71` | (−9830, −5734, −1966) → (−29490, −17202, −16000) ×2 | DampAxis lane Y rows — **kept, rev 2** (GATE 2) |
| E | 8 trailers | — | CRC32 of each owning block |

**Removed vs V299 (2110 B, all back to stock — E, assertion 2 of the build, run by run):** C1 `0x55C0E` hook, C2 `0xC4B34` telemetry cave (164 B; wrote 0x14A byte 4 bits 3–7 and byte 7 bits 6–7), C3 the 427/0x1AB torque tap (`0x55DF2..0x55E11`) — **the wire carries no kit telemetry any more; 0x1AB is Honda's motor torque again** · D1 `0x454FE` · D2 the biquad arm (`0x35A08..` + `0xC649B`) · D3 the r24 gate repoint `0x3AA96` + arm `0xC6446` (engaged r24 goes from flat 2048 to Honda's speed LERP) · D5 knee `0xC40BC` + K1 `0xC40D2` (observer-side) · D7 `0xC64DE` (an inert dormant square-wave half-period) · D8 the base-assist damper/boost/rate banks `0xCE000..0xD9FFF` minus the 12 D8k bytes · D9 the ×6 assist map (392 B; its output is dead end to end in the angle images — E4 reads gp-0x69ae directly) · D10 the LIM ceiling (72 B) · D11 `0x14120`.

**Adversarial pass on the BUILT image (four lenses, FAIL criteria written first; `analysis-2020accord/studies/release/adversarial/`):**
- **Side channels D9/D6/D7 (`LENS-SIDECHANNELS-D9-D6-D7.md`): PASS / PASS_WITH_DEFECTS / PASS.** The census premise on D9 was wrong — `gp-0x682f` is the driver bar torque, not the map output; the map revert changes none of the 17 sites. D6: 12 readers named; 0xFFFF/255 disables the bar-torque-derivative STEER_STATUS = 4 trip (disclosed). D7: inert twice over (gate `gp-0x6809` never written; amplitude table all zero).
- **Telemetry removal (`LENS-TELEMETRY-REMOVAL.md`): PASS_WITH_DEFECTS.** The telemetry cave reads 5 RAM cells, writes 2 frame-buffer bytes, clobbers only r6/r7/lp (dead at the return); exactly one jump into it (the hook); the angle cave references none of it; restoring the three windows reproduces the stock dump byte for byte. Defects: the byte-7 bits census gap (closed above); the freed bits' boot value on a stock car is BELIEF.
- **Build audit (`LENS-BUILD-AUDIT-V300.md`, rev 1 AND re-run on the rev-2 image 2026-10-15 — 766 B / 2110 B, 0 orphans, the 13 kept bytes == V299, 22/23 mutations caught, the miss a no-op): PASS_WITH_DEFECTS.** Independent rebuild bit-identical; 0 orphan bytes in both XOR sets with its own typed address sets; Kp/Kd layout verified by hand on two records per table; own zlib CRC walk 50/50; rwd decoded through a re-derived cipher == image; flasher accepts an A16B ECU; 16/16 injected mutations caught. Defects (low): the script's self-census overstates "substantive"; one assertion per guard; the rwd gate lists hyphen-A110 and comma-A160 but not hyphen-A160 (same as V299; matters only for a bench/stock-ECU flash → `--force-part-mismatch`).
- **Interlocks / downstream (`LENS-INTERLOCKS-V300.md`): PASS_WITH_DEFECTS.** Governor, cap tables, monitor tolerances, shaper, aggregator and energy-budget code bodies byte-identical to stock; the only changed thresholds are A6 and A7 (int/float twins match); every monitor compares two copies of the same chain, none compares lane torque against a base-assist bound; the "×6 lane vs Honda-scale demand byte" hazard does not exist (same D9 correction); manual driving delivers stock torque (every kept cell is behind the PID-run guard or filter-state only) except the wider EME interval; camera path confirmed inert on the V300 bytes (0/738 interpreter mismatches; I decays ×0.375/tick). Disclosures: **the A7 ladder loosens Honda's excessive-effort protection ≈ 5× in ALL driving**; with a stock camera the car is LKAS-inert + base assist, not stock LKAS; no ramp-out on a request drop; a possible one-tick D discontinuity when the camera field flips (B).
- **GATE 2 re-score on the stock plant terms (`GATE2-RESCORE-STOCK-PLANT-TERMS.md`, 4.8 s):** D3 r24 → stock **clean** (ΔPM −0.7…+0.1°, GM ≥ 20 dB, |T| 5–30 Hz ≤ −4 dB, L20 ≤ 1.01×); D5 knee/K1 not a loop term; the rest of D8 zero below ~85 deg/s in both images; **the DampAxis lane revert FAILS** (J_lo 3 m/s: GM 20 → 5.2 dB, |T| −4.2 → +5.4 dB, Ms 1.26 → 2.68; L20 1.18–1.29× at every speed) → its 13 bytes kept (rev 2). Caveats: the plant was identified with the V299-level lanes ON (stock inferred by subtraction); lane signs are BELIEF anchored to on-car facts (r24 pumps at 7 Hz, V106's DampAxis ×3 extinguished 21–27 Hz); the panel-2 common scorer was not re-run — read deltas and HF gates, not absolute PM.

**Verification (E):** assertions 48/48 (release XOR stock == the keep set; release XOR V299 == the removed set + B3x/B4x + letter + trailers, 0 stray / 0 missing; cave sha == V299; every other byte == stock; pages 0xCE–0xD9 == stock except the 12 kept bytes + the 0xD7 trailer) · CRC 50/50 + bootloader replay 49/49 · rwd decodes to the image · golden `_self_check_v300` (`eps_chain_control.py`, exported through the facade; **96 symbols**, stdout hash `740f4bcd…` unchanged) · H1 `studies/release/h1_v300_built.py` on the rev-2 image: 0/6000 + 0/5881 + 0/5381 + 0/738 + 0/4000, negatives 2056 / 118 fire.

**What the driver will feel (B, from the census — not re-measured):** hands-on base-assist feel returns to Honda's (damper banks, Coulomb relay, biquad, square-wave hold all stock; the DampAxis lane stays at the flown values); the loop's authority is unchanged (rail 2461 T); the engaged r24 lane follows Honda's speed LERP instead of a flat 2048 (predicted no change in the stutter readouts; watch F7).

**Pre-registered first-release-drive readouts (the tap is GONE — the reader sees 0x18F angle/rate, the 0xE4 setpoint, the driver torque word, speed, carControl/carOutput; attribution = carFw `39990-TVA,A16C` + fork commit):** LIVE by the setpoint-vs-wheel identity (ratio ≈ −1, R² per band) · stutter readouts per band (stall-surges/min, ratchet trains/min of turning, dwells/min, 4–8 Hz wheel-rate modulation) each vs V282 and vs routes 9c/9d · F7 = 0/100 s, ring presence ≤ 0.5 %, no new 5–30 Hz line (0x18F rate spectrum) · tracking gain per band (≥ 0.95 above 15 m/s as on 9c/9d) · the high-angle episode rule (FORK/FIRMWARE/MIXED) — with the turn lead gated off the setpoint should hold in sharp turns; a wheel that still hunts with a steady setpoint is the firmware's and is the one result that would send this back · hands-on feel in the operator's words (R9 outranks every band). **A null the reader cannot see any more:** the lane torque itself (no tap) — P/I/D identity can only be inferred from the angle response.

**Page:** https://claude.ai/artifact/8Ry8529v6FZikkiBmz6PRc (the firmware code-path page; the V300 release section first).

**Fork for this image: `Dom-release`** (upstream `823a5d5674` + 5 commits, HEAD `45a1a529c2`, PUSHED as origin/accord-PTM (2026-10-15); `docs/review/FORK-REBUILD-Dom-release-2026-10-15.md`): detection from fw alone (`39990-TVA,A16` + one capital; A160 and stock excluded), `steerControlType = angle`, `apply_steer_angle_limits_vm` on its own state then the error clip as a pure bound, 250 deg/s, DBC signal `STEER_CONTROL_ARM` = 2 every frame, idle hold, sensor-status fault, the variable-ratio map (level 16.84 as a constant), lagd guard, lane-change gate, **turn-initiation lead OFF under angle control** (the measured cause). Dropped: the params, the 0x1AB bar, the status word, all torque-mode code. Revert path: Dom `c6452361` + the V299 rwd.

**2026-11-28 (contributed, see V301):** on a 2019 A160 unit that keeps 49 bytes of page `0xC6000` and that page's CRC word through a flash, V300 rev 2 fails the start-up block check (U3000-49, no assist). V301 = V300 rev 2 + 8 bytes in that page.

### V37A — V37's 2× LKAS mod MOVED from the torque constant onto the RATE-REFERENCE MAP (built 2026-10-17, NOT FLOWN)

> **REV 3, same day (THE FLIGHT CANDIDATE): the map is a STRAIGHT LINE TO 2× THE STOCK TOP, torque 2× kept.** Operator: *"assist map should also not just be 2x slope, sorry, should just be linear with 2x the previous max."* Rev 3 = V37 (gain `0xC646C` 1782, clamps `0xC61B2/B4` 1024 carried) + [A] all 28 records Y'[i] = round(2·Ytop·X[i]/240) — slot 7 **0,17,29,34,46,92,138,183,229,344** (1.433/idx; integer walk within 1.37 counts of the line) + [B] `0xC62E6` 7680 → **15360** (exactly 2×, Honda's 1.3953 sp:fb ratio held). **301 B vs V37, 0 code bytes.** rwd `39990-TVA,A160-V37A-REV3-V37BASE-MAP.LINE.2XTOP344-GAIN1782-CLAMPS1024-FBCLAMP15360-0x13000-0x100000.rwd` sha256 `af57a2365a1781d58410039ed6acd7303d61989253be6f13bb44ce859c040ee8`; image `_v37a_REV3_plain_image.bin` sha256 `e33a97ee2a9cd8be2e4a8080c121fec74776588c46d10f35a0ae34458487805e`. **Rev 2 (`71652fa8…` / `6b457089…`, 4·idx line to 960, clamp 42865) SUPERSEDED-DO-NOT-FLASH**, renamed. Delivered (fb = 0): idx 12 T 33 (stock 23, V37 46), idx 60 T 275 (152 / 304), idx 120 T 755 (324 / 649), **P rails from idx 128 → T 820** (V37: 799 at 240). ⚠ **The line is BELOW Honda's concave reference until idx ≈ 77** (17 vs 24 at idx 12, 0.71×), equal there, 2× at the top (344 ≈ 44.5 deg/s vs 22): small corrections ask a slower wheel than stock, pushed 2× as hard; the low-idx damping fraction is at or above stock's (K ≤ 1 where V276 rang). The same 2× top flew as V278 rev 3 (Honda's shape, ×6 torque: 42 deg/s hands-light, no ring); the straight line flew as V280 rev 2 (to 1032). 69/69; golden `_self_check_v37a` repointed to rev 3 (97 symbols, hash unchanged). **Rev-3 delta re-check PASS_WITH_DEFECTS** (`docs/review/ADV-V37A-REV3-DELTA-2026-10-17.md`): 301 B vs V37 all explained; CRC 49/49 + 50/50; all 28 records == round(2·Ytop·X/240) from stock; LERP within 1.37 of the line; stock clamp would bind from idx 169, 15360 leaves E able to reach −4352 at the top; rail idx 128 / T 820; crossing with Honda's curve corrected to idx 76–78 (below stock for idx 1–75, above from 78; lane torque ≥ stock at every idx); OPEN inherited: DTC 0x5E under a stalled railed lane. Sentinel pulse: 820 T for 2.048 s chasing 44.5 deg/s (V37 794 chasing 22). **Pre-registered read:** full-demand hands-light rate ≈ V278's 42 deg/s (stock 24); low-demand rate per idx 0.7–1× stock; null (rate ≈ 24) ⇒ inert. **The rev-2 box and the rev-1 text below are the record of the superseded designs.**


> **REV 2, same day (the flight candidate): V37's 2× TORQUE IS KEPT.** The operator corrected rev 1 — *"no, peak torque should be 2x and peak angle velocity setpoint should be 2x too."* Rev 2 = V37 (gain `0xC646C` 1782, clamps `0xC61B2/B4` 1024, all carried) + [A] the map line (slot 7 Y = 4·idx, no cap) + [B] `0xC62E6` 42865. **350 B vs V37, 0 code bytes.** rwd `39990-TVA,A160-V37A-REV2-V37BASE-MAP.SLOPE2X.NOCAP-GAIN1782-CLAMPS1024-FBCLAMP42865-0x13000-0x100000.rwd` sha256 `71652fa89e2bc90b1f54a5b3f5acc717df18ec4f14666cc892018666430ee0b0`; image `_v37a_REV2_plain_image.bin` sha256 `6b457089a831d27c8a2bad7c1ce6842b99cd5efea2e0cf8c5b8d3222de153413`. **Rev 1 (`c9bd3446…` / `7cb6fd3a…`, torque reverted to stock) is SUPERSEDED-DO-NOT-FLASH**, renamed on disk. Delivered (fb = 0): idx 12 T 94 (stock 23, V37 46), idx 32 T 317 (76 / 153), idx 60 T 769 (152 / 304), **P rails from idx 63 → T 820 = 2 × Honda's 410, under the 1024 clamp** (V37 reaches 799 only at idx 240). 69/69; golden `_self_check_v37a` repointed to the rev-2 image (97 symbols, hash unchanged). **Rev-2 delta re-check PASS_WITH_DEFECTS** (`docs/review/ADV-V37A-REV2-DELTA-2026-10-17.md`): 4 payload bytes + 0xC6FFC vs rev 1, nothing else; CRC 49/49 + 50/50 on image and decoded rwd; rail +820 (P railed), +827/−828 with the sum clamp loaded, the 1024 clamp cannot bind (needs 19,020 at the tail vs 15,360 held), no truncation; no lane-derived threshold in (799, 828]; OPEN: DTC 0x5E observer under a prolonged stall at the rail (BELIEF more reachable than V37, which gave ~320 at idx 63) — **watch the DTC 0x5E latch on the first drive**; sentinel fade 16/tick from 0xC63F6 unchanged, the new exposure is dwell time at the rail. Risks move accordingly: authority is V37's 2× but reached from idx 63 instead of 240; V280's 7 Hz stall mechanism at 1/3 of V280's torque; the 0xE4 RX-fault sentinel pulse = 820 T for 2.048 s chasing 123 deg/s (V37: 794 T chasing 22; `0xC63F6` 16→328 mitigation NOT applied). **The text below this box is the REV 1 record (torque reverted); its "Honda's 410" and "halves" sentences do not describe rev 2.**


**Base and identification.** The operator's Downloads file `39990-TVA,A160-V37-2xTorque.rwd` (sha256 `8a809d1b…4202da`) is **V37 byte-exact** (= `39990-TVA,A160-V37-V36-DTC0x49-OFF-torqueMax255-rateMax65535-dtcGate255-…rwd` in accord-firmwares; decrypts to `_v37_plain_image.bin` sha256 `9ce66090…`). Naming per the operator (V36→V36A): **V37A**. Script `analysis-2020accord/builds/v18_v49/build_v37a_tva.py`; rwd `39990-TVA,A160-V37A-V37BASE-MAP.SLOPE2X.NOCAP-GAIN891-CLAMPS512-FBCLAMP42865-0x13000-0x100000.rwd` sha256 `c9bd34460010348cc310492aec761763b4b151aa855f3f6a9bab3e750f2d0163`; image `_v37a_plain_image.bin` sha256 `7cb6fd3a39116d947c4ff63802974afa9628103bada77957c909f4e9cd919930`. Exactly one on disk, in `../accord-firmwares`.

**The ask, verbatim in substance:** change the 2× implementation from a 2× LKAS gain constant to the LKAS angle-velocity setpoint table having a 2× slope w.r.t. the CAN input, with the top cap removed (fixed 2× slope all the way up).

**Cells (cal-only, 356 B vs V37, zero code bytes):**

| cell | stock | V37 | V37A | what |
|---|---|---|---|---|
| 28 assist-map records via `0xC9A88` (`0xE4000..0xE8105`), Y[1..9] | concave, slot 7 = 0,24,42,50,62,100,126,154,166,172 (slope 2/idx to idx 32, cap 172) | = stock | **slot 7 = 0,48,80,96,128,256,384,512,640,960 = 4·idx exactly at every idx 0..240** (other records: 2× their own Y[1]/12 slope, rounded; selectors 0/2/4/5 deviate ≤ 1.17 counts from a line) | the rate loop's REFERENCE |
| `0xC62E6` | 7680 | 7680 | **42865** | fb clamp on the lagged wheel rate r26; = round(7680·960/172), Honda's 1.3953 sp:fb ratio held at the new top. Without it fb freezes at ≈31 deg/s and E could never go negative above sp 240 (idx 60). 3 readers, all `ld.hu` (0x28F96/9C/B8) — orchestrator's own positive-controlled scan |
| `0xC646C` | 891 | 1782 | **891** | arb Q15 output gain = the LKAS forward gain on this image (`ld.h 0x746c[tp]` @0x2A1EE; no V57 decouple here) + 4 other `ld.hu` readers (0x2B656/0x2C488/0x36686/0x3684A) that also go back to stock |
| `0xC61B2` / `0xC61B4` | 512 | 1024 | **512** | limit&pack / lane output clamps; 410 < 512 never binds |
| CRC trailers `0xC6FFC`, `0xE4FFC..0xE8FFC` | | | recomputed | walk 49/49, chain 50/50 |

Carried from V37 unchanged: V36 debounce (`0xC64B4..B7`=0xFF, `0xC61C0/C2/C4`=0xFFFF), V37 DTC-0x49 gate `0xC64B8`=0xFF, `0xC64DE`=0x1B, corridor ×4 + boost floor 4096 (int+float), PN bytes. No telemetry cave exists on this base.

**Delivered surface, from the images through the golden model (fb = 0 bound):** idx 12: sp 24/24/48, T 23/46/47 (stock/V37/V37A); idx 32: 62/62/128, T 76/153/158; idx 60: 95/95/240, T 152/304/384; idx 64+: V37A P railed 15360 → **T 410 = Honda's rail** (stock 399 at idx 240, V37 799). **P rails from idx 63 on V37A at a stalled wheel; stock never rails** (Kp climbs 248→512 over idx 0..68, so stalled-wheel P grows ~idx²). At idx 120 the loop nulls at ≈62 deg/s (stock/V37 ≈19). **Peak LKAS torque HALVES vs V37** (Honda's again); the reference is 2× at small signal and 5.6× at the top (≈124 deg/s vs 22).

**Class.** The REFERENCE lever (V276 ×6 → V278 ×2 → V280 line to 1032, all at ×6 torque) applied for the first time to a STOCK-TORQUE image: moves what the loop asks for, puts how hard it pushes back to Honda. Cal-only, no cave.

**Verification.** 69/69 build checks (24 load-bearing by the audit's census; 15 vacuous, ~10 readback); independent rebuild bit-identical; CRC two ways; rwd payload == image; golden `_self_check_v37a` (97 symbols, hash `740f4bcd…` unchanged); the Downloads rwd decrypts to the base. **Adversarial pass, four lenses, NONE "do not flash"** (`docs/review/ADV-V37A-*-2026-10-17.md`): ARITHMETIC PASS_WITH_DEFECTS (no overflow/sign/truncation; Y read `ld.hu` + `mulh`; idx ±240 via 0xC64F0/F1; n hard-coded 10; mirror reproduces rail idx 63 / T 410) · UNITS PASS_WITH_DEFECTS (16.1257 wire/idx and DC 30.89 re-derived; max idx 238/239 by sign so top sp 952/956; "2× slope" exact only in the first segment, 2.0→5.6× to the top; the P/sum clamps bind at |E| 5650 so above sp 177 the reference raises authority not rate) · BUILD AUDIT PASS_WITH_DEFECTS (hashes reproduced, 0 unexplained bytes, headers == V37; gap: a +1 on an interior knot of a non-live record would pass the script) · INTERLOCKS PASS_WITH_DEFECTS (gp-0x6a32 has zero readers besides the lane; map table read only by the lane + a dead twin; no stall/overload timer; soft-EME floor 4096 ≫ 417).

**Risks to accept, stated before the drive:** (1) authority halves vs V37; (2) P rails from idx 63 at a stall — V280's 7 Hz "small signal riding on a large one" mechanism is reachable at 1/6 of V280's torque (BELIEF: milder); (3) the 0xE4 RX-fault sentinel (0x7FFF → idx 238) now rails P for the 2.048 s ramp-down at 410 T (stock 397, V37 794) chasing 123 deg/s instead of 22 — Honda's torque, half of V37's, longer push; mitigation cal `0xC63F6` 16→328 exists, NOT applied; (4) V36/V37 trips stay OFF, so a driver holding the wheel gets no firmware override (D2); (5) DTC 0x5E observer under a stall at the rail — BELIEF, unverified (D1).

**Pre-registered read (free on the wire, one engaged episode):** achieved wheel rate per idx at idx ≤ 60 DOUBLES vs V37/stock (0.26 → 0.52 deg/s per idx); full-demand hands-light rate well above stock's ≈24 deg/s, well below 124 (torque-limited). **Null:** rate per idx unchanged ⇒ the map is not the live setpoint source on this image (selector ≠ 7) ⇒ inert, not harmful.

**Page:** https://claude.ai/artifact/TavHVFCPZmYEeNng6e5Loq · handoff `docs/handoffs/2026-10/HANDOFF-2026-10-17-v37a-reference-map.md`.

### V37A-A340 REV 3 — the 2× "PTM-lite" mod PORTED to the 39990-TVA-A340 firmware (2026-11-01, BUILT, NOT FLOWN)
**Base = A340 STOCK** (`accord-firmwares/analysis-2020accord/other bins/39990-TVA-A340.bin`, sha `01a53539…f071`), a DIFFERENT
COMPILE of the application (C30_802_D_12_00) — no A160 address carries over; every cell re-found by function (Ghidra `/A340_stock.bin`,
traces in `docs/specs/design/a340/`). Script `analysis-2020accord/builds/a340/build_v37a_a340.py` (125/125, writes only with
`ACCORD_V37A_A340_WRITE=1`). Image `_v37a_a340_REV3_plain_image.bin` sha **`8654c02f8ddbe9b94d426081145c06ef33955a769c406665218bcdfb5dfb7aca`**;
rwd `39990-TVA,A340-V37A-A340-REV3-MAP.LINE.2XTOP374-GAIN1776-CLAMPS900-FBCLAMP15360-V36PKG.DTCGATE.STOCK-0x13000-0x100000.rwd` sha
**`cf9f4adf6671b48866b12ed312a0220f788eed01f07e23defd2253435d9592d9`**. 412 B vs stock in 4 CRC blocks, no code bytes.
Cells (A340): gain `0xC648A` 888→1776 · clamps `0xC61C2`/`0xC61C0` 512→**900** (= 2 × stock peak 450; A340's 20480 P/sum clamps and
1.066 lag DC would otherwise give 2.28× at the 1024 clamp — REV 1/2 superseded) · map = all **36** speed-scheduled records (ptr tables
`0xC72A4/0xC72D4/0xC7304`) Y → line to 374 · fb clamp `0xC62F8` 7680→15360 · debounce `0xC61D0/D2/D4`→0xFFFF, `0xC6504..07`→0xFF ·
EME step `0xC652E` 27 · corridor `0xC679E/A0/AA/AC` ±4096 + f32 `0xC65E8/EC/FC/0x6600` · boost `0xC67B8/BA/BC` 4096 + f32 `0xC6614/18/1C` ·
PN `0x13109`, `0x14120`. 🛑 **`0xC6508` LEFT AT STOCK 112** (REV 2 had 0xFF): on A340 it is ALSO the driver-override demand cut
(`0x2A076 cmp r11,r15 ; cmovh 0,r10,r10`) — the B-type fade records stay at 255 on A340 whereas A160's reach 0 at X=112, so the byte is the
only cutoff. Consequence: the soft DTC-0x49 counter stays live (the V37 mask is not ported). Adversarial: Lens A PASS_WITH_DEFECTS
(2× holds at full demand < ~70 km/h; 2.18×/2.39× at 90/130 km/h on the clamp edge; fb-only ceiling 274→900), Lens B PASS_WITH_DEFECTS
(three weak script guards, since fixed), Lens C FAIL on REV 2 → fixed in REV 3. Page https://claude.ai/artifact/4xPMkqRT1czKaemNg55fJw.
**V300 → A340: MAPPED, NOT BUILT** — see `docs/specs/design/a340/PORT-SPEC-A340-2026-11-01.md` (the cave re-assembly step was stopped
three times by the safety classifier; no 6× bytes exist).

### V300-A340 REV 1 — the 6× angle-loop mod PORTED to 39990-TVA-A340 (2026-11-01, BUILT, NOT FLOWN)
Base = A340 STOCK. Script `analysis-2020accord/builds/a340/build_v300_a340.py` (143/143; re-assembles the cave from
`a340_cave_listing.py` and runs its H1 on the built bytes; writes only with `ACCORD_V300_A340_WRITE=1`). Image
`_v300_a340_REV1_plain_image.bin` sha **`597f32caa94949e2f54cbd18d2fb9c5983c745cd9c9f98b8a13d387632086cd1`**; rwd
`39990-TVA,A340-V300-A340-REV1-ANGLELOOP.KP7.KD48.KI20.ICL8192-GHALF.CAMSAR7-AUTH5328.CL3072-NODAMPAXIS.EME5120-0x13000-0x100000.rwd`
sha **`6cd332022e2abf5c49f554fb5bcfbee0c6cc138b832d538aa7fc9eb1f1de707d`**. 821 B vs stock, 4 CRC blocks. F181 `39990-TVA,A34C`.
**Class:** V300's loop (C3-rev2-P + camera gate, two-level A3 bound, 1229 freeze) re-registered for A340's lane: cave 0xC4C00
(260 B, sha 3e14a246…, link r7, freeze-out r13, scratch r10/r16, E in r9; gp 6a8e/6a2e/4ec0/69c8/6da0), 7 code sites (0x292EE,
0x29E68, 0x29E6E, 0x2A334, 0x2A340 `jarl 0xC4C00,r7`, 0x2A3D4, 0x2A622 → 0x7E88), private gain 0xC6E88 = 5328, clamps 3072.
**Gain re-expression** (A340: P = (E·Kp)>>3 with 8-bit Kp, I inc ((e5·Ki)<<2)>>3): Kp 7, Ki 20, Kd 48, cave G/S table ÷2
(round-half-up), CAM decay sar 7 — P and I per unit error equal A160's. A160's P/sum clamps 15360 and output lag 992/507 ported
(A340 stock 20480 / 1005·324 would put the rail 7 % higher). Rail 2472 (A160 2461); 3072 clamp does not bind.
Carried as A160 V300: A4 fb-lag 0/8192/65535/DB 0, ICL 8192, A5 dir-2 fade u8 tables := A340 dir-0 values, A7 EME ±5120/5.0, D6
debounce (**0xC6508 STOCK**). NOT carried: DampAxis rows/alpha2 (GATE 2 not re-scored on A340's plant), D7, D11, telemetry.
Verification: cave H1 0/20000 (control 0/20000, negative controls fail), decode_refs clean, encoder reproduces the 7 A160 V300
edits, Ghidra decode of the built image's cave == listing (orchestrator). Adversarial lenses A/B/C: see the handoff.
**REV 2 (2026-11-02) — supersedes REV 1 (deleted).** Adversarial Lens C FAILED REV 1: it omitted the 13 DampAxis bytes that A160's
GATE 2 re-score showed are required with this exact controller (stock rows → GM 20 → 5.2 dB at 3 m/s), and no A340 GATE 2 exists.
REV 2 carries them: rows `0xD7A5C`/`0xD7A6C` := −29490,−17202,−16000 (same addresses, X and structure as A160) and the A340 producer
alpha2 **`0xC40D4`** 22 → 14 (A160's `0xC40DC` holds other data on A340). Image `_v300_a340_REV2_plain_image.bin` sha
**`21fc57834940825447aad04048ece4bc25d318f933d6c7f6af53f3cd7193575e`**; rwd `…V300-A340-REV2-…DAMPAXIS.V299.A3400C40D4.14.EME5120…rwd`
sha **`b6f6c960a2602a9e06446036ec55486025ad66970d4bca24ad44b7c06e3de3e4`**; 838 B vs stock in 5 CRC blocks (adds 0xD7). Lenses on REV 1:
A PASS (Ghidra decode == listing, 200k-vector sim, widths, liveness), B PASS_WITH_DEFECTS (script guards, since fixed), C FAIL → REV 2.
BELIEF carried from A160: GATE 2 margin on the A340 plant (K1 900 both, K2 1157 vs 1159, different base-assist bank).
**REV 3 (2026-11-02) — supersedes REV 2 (deleted): + the DTC-0x49 counter mask (row D6b), see "V37A-A340 REV 4" below for the mechanism.**
Image `_v300_a340_REV3_plain_image.bin` sha **`dc30a73b104d03b1550ed23aa1088278d1f5cfa5257dbaa095a091de137a56e0`**; rwd
`39990-TVA,A340-V300-A340-REV3-ANGLELOOP.KP7.KD48.KI20.ICL8192-GHALF.CAMSAR7-AUTH5328.CL3072-DAMPAXIS.V299.A3400C40D4.14-DTCB.MASK7D28.EME5120-0x13000-0x100000.rwd`
sha **`2819a6f2d197327684e9a8831a938664588e567247c17f2efabec77d5ad49917`**. 842 B vs stock in 5 CRC blocks; vs REV 2 exactly `0x2961E/F`, `0x29630/1`
(`09 75` → `29 7d` twice) + the 0xC4FFC trailer. 159/159 (92 substantive); D6b constants asserted == the 2× script's. NOT FLOWN.

### V37A-A340 REV 4 — the DTC-0x49 counter MASK the port had left out (2026-11-02, BUILT, NOT FLOWN) — supersedes REV 3 (deleted)
**Operator:** *"we didn't make sure the same DTC 0x49 safeguard placed in A160 was done in A340. Make sure this DTC does not fire for the A340."*
**Why it was open:** A160 V37 masks the counter by `0xC64B8 := 0xFF`. On A340 the twin byte `0xC6508` is ALSO the hand-override demand cut
(0x2A068 → 0x2A076), so REV 3 kept it at 112 and the counter stayed live with the V36 package = the A160 V36 regression by construction.
**Edit (i), 4 code bytes:** `0x2961C` `85 67 09 75` → `85 67 29 7d` and `0x2962E` `85 3f 09 75` → `85 3f 29 7d` — the two counter-B gate
reads `ld.bu 0x7508[tp]` become `ld.bu 0x7D28[tp]` = `0xC6D28`, a stock-0xFF byte in the unreferenced run [0xC6D28,0xC6FF0) (parity-exact scan,
6-byte XIV, ld.hu/ld.w spans, pointers all null; the neighbouring LERP table ends at 0xC6D27 under a `< cal[0x7d1c]` guard). Even displacement
⇒ hw1 unchanged. `0xC6508` stays 112 and keeps its other 4 readers (override cut + 3 in the uncalled twins `FUN_0002ae74`/`FUN_0002b4a0`).
**Mechanism (EVIDENCE, tracer + orchestrator disassembly):** counter B `gp-0x671e` (u8); operand `gp-0x67f5` = rectified hand-torque index, u8
clamped ≤ 254; `0x295B8/BC` load `0xC6530/31` (50/50), `0x295C4 add`, `0x295C6 zxb` ⇒ threshold 100; `0x295C8 cmp; bc` → else `0x295CC`
STEER_STATUS 7 (`gp-0x67cd`) + `FUN_00016ed0(0x49,1,1,1)` + counter reset. `< 50` path `0x2962A..0x29644`: reset unless hand > gate AND r22 ≠ 0;
`≥ 50` path `0x29600..`: free-runs unless status(`gp-0x67c8`) == 2 and r22 == 0 (then consults the gate at 0x2961C with `cmovh 2,r11`).
With gate 0xFF: `hand > 255` never ⇒ counter 0 every tick ⇒ the ≥ 50 phase and the trip unreachable. Same instruction sequence as A160
`0x291E0..0x29236` (19/86 bytes differ: displacements + r11/r10) ⇒ the semantics A160 has flown since V37. Cal-only alternative (raise
`0xC6530/31`) REJECTED: byte-truncated sum ≤ 254, counter still free-runs above 50 ⇒ only delays. Residual case: a RAM counter ≥ 50 at the
first start after the flash gives at most ONE trip then pinned (BELIEF the reset clears RAM; A160 V37 onto a tripped V36 ECU showed none).
**Build:** `builds/a340/build_v37a_a340.py` REV 4, 142/142 (49 substantive), < 10 s; `byte_readers` (parity-exact) added because `tp_readers`
counts the odd neighbour (0x46020/0x460F0 read 0xC6509); byte-exact mirror `dtc49_counter_b_tick` + sweep (stock gate: fires up to 3× / 250
ticks and re-arms; masked: max counter 0, 0 trips from any start < 50). Image `_v37a_a340_REV4_plain_image.bin` sha
**`5b71a52d4208f03eb225cabc5426e3f063c557682369db462ce82bf310cfd98e`**; rwd
`39990-TVA,A340-V37A-A340-REV4-MAP.LINE.2XTOP374-GAIN1776-CLAMPS900-FBCLAMP15360-V36PKG.DTCB.MASK7D28-0x13000-0x100000.rwd` sha
**`e7728d58a12958a69a2f8441b83d5cf918f31ba0d3f5548ae5e0725f8b6fd2e6`**. 416 B vs stock in 4 CRC blocks; vs REV 3 exactly the 4 hw2 bytes +
the 0xC4FFC trailer. **Adversarial pass:** A/B/C all PASS_WITH_DEFECTS, none DO_NOT_FLASH (A: own mirror 0 mismatches, boot init starts the counter at 0, loads decode as ld.bu 0x7D28[tp]; B: fresh rebuild == hashes, all bytes attributed, 11 mutations caught, A160 claim 19/86 verified; C: host private 6 ways, twins dead 3 ways, override cut byte-identical, DTC 0x49 has no reachable setter left, 0x23 untouched, GATE 1/2 unaffected). Page https://claude.ai/artifact/4xPMkqRT1czKaemNg55fJw (section "DTC 0x49 on A340");
handoff `docs/handoffs/2026-11/HANDOFF-2026-11-02-a340-dtc49-mask.md`. **Coverage lost:** counter-sourced DTC 0x49 / STEER_STATUS 7 (as A160
since V37); STEER_STATUS 7 still reachable from the fault block 0x29570. Lens C census: DTC 0x49's only two setters are the counter trip and its dead twin ⇒ NO reachable code sets 0x49 after this build; DTC 0x23 (12 setters) untouched; STEER_STATUS 7 (fault block) and 4 (counter A, held off by V36 cals) still reachable; STEER_STATUS 2 from this counter is gone (as A160 V37). Lens A: hand index gp-0x67f5 saturates at 255 (not 254), both masked compares are strict; r22 = clamp(gp-0x6976, ±LERP); boot zero-fill 0x14720 + .data copy (flash 0x87320.. → RAM 0xFEDF11C0; counter from 0x87A42 = 0) ⇒ the residual ≥50 start is unreachable; gp-0x67cd << 4 is the 0x18F STEER_STATUS nibble (FUN_000569CC). BELIEF (Lens A residual): a cal overlay copy to 0xFA800000 at boot with runtime write helpers having no static caller — same exposure as every cal on A160.

### V300-A340 REV 3 — FLEW 2026-11-16 on a third-party user's 2.0T car: the wheel BUZZED, engaged and in manual (see REV 4)
User's words: "fantastic" + "a slight buzz on return to center movements between 11 and 1, even without starpilot engaged". Route
`27da1a2b0cde4a09|00000055--a39019e01a` (F181 `39990-TVA,A34C`); stock baseline same car `…|0000005d--ff985a4e01`. Instrument: 0x14A wheel
rate, 10 Hz high-pass, 0.32 s rms (BZ), buzz = BZ > 4 deg/s; cell v > 8 m/s, wheel still, |ang| < 10°, light torque: engaged 8.91 / 88.9 %
(stock 0.81 / 0.6 %, A160 V300 ≤ 0.63 / ≤ 0.4 %), manual 48.1 % (0.1 %, ≤ 0.2 %). Manual buzz has request = 0, cmd = 0 throughout.

### V300-A340 REV 4 — REV 3 with the DampAxis lane left STOCK; F181 A34D (2026-11-17, BUILT, NOT FLOWN) — supersedes REV 3 (rwd removed)
**Class of intervention:** a REVERT of one carried lever on the A340 port, not a new lever. Image `e73278a1f682da2aa0a2c5ea3012a6bc7c554bb41dfb2accd23f6bd399aaf2c6`,
rwd `4bc6327084e7da45eebd123e7ba9855c039b17de06de67c8408aff912452bcdc`, 825 B vs A340 stock in 4 CRC blocks; vs REV 3: rows `0xD7A5C..61`,
`0xD7A6C..71` → stock (−9830,−5734,−1966), `0xC40D4` 14 → 22, `0x1310D` 'C' → 'D', trailers `0xC4FFC`/`0xD7FFC`; no code byte. Script
`analysis-2020accord/builds/a340/build_v300_a340.py` (164/164, 96 substantive).
**Why (🛑 RULE 6 again — a lever is only in force where the car reads the record you edited, and it is in force WHEREVER a car reads it):**
REV 2 carried the 13 DampAxis bytes "same addresses". The consumer reads `ptr[mode]` (A340 table `0xCBE40`), mode from the chassis-key table
`0xCD000 + 0x24·row` (+0x12..15 = [manual, manual, engaged, engaged]). A160: 26/27 = TVCA4's ENGAGED modes only. A340: 26/27 = TWAA0/TWAA1 =
[26,26,27,27], manual AND engaged, and no other key (A340 TVCA4 = 16..19; TVCA3/TVCX0/TVCA6 = 24,24,25,25; TWAA3 = 20..23; TWAA4 = 28,28,29,29).
The user's car is TWA (2.0T) ⇒ BELIEF key TWAA0/1 ⇒ ×3/×3/×8.1 acceleration feedback hands-on in manual, never flown before. With the request
off nothing else in the build acts dynamically (audit of all 842 B). Lane's own loop: −180° at 81–130 Hz with 2–3 ms delay, clamp ±511 ⇒
constant-amplitude cycle; aliases 15.2/19.2 Hz vs measured 16.3 Hz. Lane chain/gain identical on A340 and A160 (ratio 1.0 to the governor).
**GATE 2 (angle loop on the stock lane, A340): PASS-WITH-DEFECTS** — fails the release gate only at J_lo, 3–8 m/s (+5.4 dB at 11 Hz, corner
BELIEF inadmissible); central A340 estimate GM ≥ 18.3 dB; intermediate doses (×1.5, ×2, α2 14) rejected: the stock lane-loop margin is only
known to lie in (0, 7.5 dB]. **Adversarial A/B/C: all PASS_WITH_DEFECTS**, none DO_NOT_FLASH (C's literal bar is met only at 0.1× A160 damping
at creep — ruled a stated risk). **Risk:** no car has flown the angle loop on the stock lane (A160 kept ×3 by its GATE 2; on the ×6 rate loop
stock left low-speed grinding → V106 ×3, and ×0.25 = V94 was stopped). **Instrument for its own edit:** BZ cell (clean: median < 1.0, < 2 %
above 4) and the 8–20 Hz band engaged at 1–8 m/s (clean p50 ≤ 1.5 / p90 ≤ 3.0; revert ≥ 2 s above 4 deg/s); F181 `,A34D` identifies the build.
**Null licenses:** buzz unchanged ⇒ the lane is not the cause; manual clean + engaged buzzing ⇒ the angle loop on this plant.
STOCK-A340 revert rwd re-packed to accept `,A34D` (sha `51be7dd8…`, payload unchanged). Open: the car's coded key; A160 V300 on non-TVCA4 A160
keys = stock rows + α2 14, never scored. Page https://claude.ai/artifact/RKPUALFvKXPthPGbmuj2a6; handoff
`docs/handoffs/2026-11/HANDOFF-2026-11-17-a340-buzz-rev4.md`; studies `analysis-2020accord/studies/a340_buzz/`, `rlog-tools/studies/a340_buzz/`.

### V301 — V300 rev 2 + the page-0xC6000 checksum fix for units that keep part of that page; F181 A16C (2026-11-28, BUILT; FLEW 2026-11-28 on ONE third-party car, a 2019 Accord Hybrid, key TWAA1 — NOT on the operator's car) — contributed build
**Class of intervention:** a CRC-only change inside one calibration page; no lever, no code byte, no tuning cell. Rwd
`992abbc28311b828c424fbb087060f4190a659bb49013e13ccfc37a1beed449f`, payload [0x13000,0x100000) `2bb82a02…e920`. Vs V300 rev 2: `0xC6D20..23`
`0xFF` → `5f 62 10 33` (CRC forcing bytes, solved linearly) and the page CRC word `0xC6FFC..FF` → the STOCK word `0xEF3C9E0C`; nothing else.
Script `analysis-2020accord/builds/v108_plus/build_v301_tva.py` (34/34 with `ACCORD_V301_BASE=rwd`; the default calls `build_v300_tva.build()`).
**Why (EVIDENCE, flash read-back on that car):** plain V300 failed the application's start-up block check there (event 0x15 detail 0x4007 = CRC
mismatch at walk index 6 = page 0xC6000; U3000-49; no assist). The unit keeps 49 data bytes of the page, descriptor byte `0xC6FF3` (00, files 01)
and the page's OLD CRC word `0xD895ECBA` through an update, and its other page bytes equal the file; V300's 46 data bytes in the page
then break the kept word. With the page CRC forced to the stock value, the kept word stays valid (CRC-32 is affine), and a unit that takes the
whole page from the file gets a matching word. The kit's older `analysis-2020accord/lib/flash_eps_PD_4096.py` expects `0xD895ECBA` as the A160 stock CRC of this
page and writes nothing in it ("This will cause eps error").
**Flight (EVIDENCE, one drive):** clean start (fault records read after it), assist, carFw `39990-TVA,A16C`, angle control; 19 min, 482 s lateral active at 7.5–32.6 m/s
with stock ACC; no steering fault. **Instrument for its own edit:** the EPS fault records (event 0x15 must not fail again); the edit has no
on-wire effect. **F181 is NOT advanced** (forks fingerprint A16C, and the rwd is byte-identical to the flown file), so a route cannot tell V301
from V300. **Open:** what keeps the bytes and which units do (not known; descriptor byte 3 is not a reliable sign: the A340 stock dump also has
00 there and V300-A340 REV 3, which changes the page, ran with assist). Two 2019 A160 cars are known to lose assist after a build that changes page
0xC6000: this one with V300, and a 2019 Accord LX with the 2x build V37 (reported, not read back). V37A and the A340 builds change the same page and
are NOT fixed; the same fix might apply, but each needs its own build, checks and test. Write-up
`analysis-2020accord/studies/release/BUILD-V301-REPORT.md`.
