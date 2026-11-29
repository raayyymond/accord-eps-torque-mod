# BUILD V301 — V300 rev 2 + the page-0xC6000 checksum fix (built 2026-11-28; flown on ONE 2019 car)

> **Contributed note.** The analysis, the fix and this text were made by Claude (an AI model by Anthropic), working
> with the owner of the car below, who did the flashing and the driving. One car only. No warranty; the kit's Safety
> section applies. **E** = evidence (method given) · **B** = belief (an inference, not checked).

## 0. In short

- On a 2019 Accord Hybrid (EPS `39990-TVA-A160`, variant key `TWAA1`), V300 rev 2 flashes cleanly, but the EPS then
  starts without assist and sets U3000-49. Cause (E, §2): this unit keeps part of the calibration page `0xC6000`
  **and the page's old CRC-32 word** through a flash. V300 changes other bytes of that page, so the kept word no
  longer fits and the start-up block check fails.
- **V301 = V300 rev 2 + 8 bytes in page `0xC6000`:** 4 bytes at `0xC6D20` (unused `0xFF` space) make the page's
  CRC-32 equal the stock page's, and the CRC word at `0xC6FFC` is set to the stock word. No code byte changes. F181
  stays `39990-TVA,A16C`, so forks treat it like V300.
- Flown on that car on 2026-11-28: clean start, assist, a 19-minute drive with 8 minutes engaged at 17–73 mph with
  the car's own adaptive cruise. **Not flown on the kit author's 2020 car.**

## 1. Artifacts and rebuild

| item | sha256 |
|---|---|
| rwd `39990-TVA,A160-V301-RELEASE.REV2BASE-C6PAGE.STOCKCRC-FORCE4.C6D20-A16C-0x13000-0x100000.rwd` (the file flown) | `992abbc28311b828c424fbb087060f4190a659bb49013e13ccfc37a1beed449f` |
| payload `[0x13000, 0x100000)` | `2bb82a029dc9b06633d70c8d0c035dd9fd3b4eb3e8dd8d63fe547f7b895be920` |
| base: V300 rev 2 rwd | `42f562c069d39c877b66067fe56c6437c43b1609c48ffec8a83dc7303b8e7603` |

Script `analysis-2020accord/builds/v108_plus/build_v301_tva.py`. By default it calls `build_v300_tva.build()`, so it
needs V300's inputs under `ACCORD_FIRMWARE_ROOT`. With `ACCORD_V301_BASE=rwd` it decodes the V300 rev 2 rwd and the
stock rwd `39990-TVA-A160-RECONSTRUCTED-v9b-0x13000-0x100000.rwd` from `flashing-2020accord/rwd/` instead. Both ways
must give the same payload and rwd, because the script asserts both hashes in both modes. `ACCORD_V301_WRITE=rwd`
writes the files. Run here with base = rwd: 34/34 assertions, and the rwd is byte-identical to the file in the car.
**The default mode (30 checks) was never run here:** V300's inputs are not available outside the kit author's
firmware root.

## 2. Cause

**Symptom (2026-11-27, plain V300).** The flash completed without error (the kit's
`flashing-2020accord/eps-update-tva.py`, unchanged, run on a comma three). At the next start: no assist, active codes
U3000-49 and U0416-68 (event 0x51, invalid data from the stability-control module; B: it does not disable assist,
because its entry in the event table at `0xB7D3C` lacks the class bit 0 that event 0x15 has; B: a consequence).
The EPS fault records (`22 48 FE`) held **event 0x15, detail 0x4007**. Stock flashed back: assist returned at once.

**The start-up block check (E: Ghidra decompile and listing of the A160 application; this code is the same in stock
and V300).** `FUN_0005C5FE` runs once per power-up, before the task loop. It walks the block descriptors from `0xFF0`
in the bootloader area on into the application chain, checks each block's CRC with the hardware CRC unit (B: equal
to zlib CRC-32, as every stored word matches zlib) and stops at the first failure: detail `0x2001 + index` for a
structural error, `0x4001 + index` for a CRC mismatch. A failure latches event 0x15 (U3000-49) for the power cycle
and puts the EPS in its failsafe state. **0x4007 = CRC mismatch at index 6 = page `0xC6000`** (B, strong: the
application chain from `0xC4FF0` is main, `0xC5000`, `0xC6000`, … after four bootloader blocks, and fixing this page
alone removed the fault). It is not the bootloader's walk in `lib/verify_bootloader_crc.py` (`walk()`, NRC 0x72),
which V300 passes.

**What the flash held (E: read-back on the car, 2026-11-28).** Method: a test build = V300 + the fix of §3 + a small
read patch in the main block (a 4-byte call at `0x4F10C` and a 30-byte routine at `0xC4E00`). With it, a longer form
of the existing diagnostic read `22 48 FE` (normally 480 bytes of stored fault records) returns 480 bytes of flash
from an address in the request; the routine writes nothing. The test build was flashed and the pages were read; then
V301, which has no read patch, was flashed over it. Page `0xC6000`, all 4096 bytes:
- All 50 bytes where the flashed file differs from stock (V300's 46 data bytes, the 4 forcing bytes) hold the
  file's values.
- **49 other data bytes hold values that are in neither file**: `0xC6060`, `0xC6064-65`, `0xC6068-69`, `0xC613A`,
  `0xC614A-4B`, `0xC614E-53`, ten bytes in `0xC633E-0xC6368`, `0xC646C`, 24 bytes in `0xC687E-0xC68D0`. They differ
  from the file values by up to about 9 % (read as 16-bit values; the cell widths are not known). Example: the u16
  at `0xC646C` (a lane output scale that stock reads) is 888 on this unit and 891 in the files.
- Descriptor byte `0xC6FF3` is `00` (files: `01`). The CRC word is **`0xD895ECBA`**; the file sent `0xEF3C9E0C`.
- CRC-32 of the stored `[0xC6000, 0xC6FFC)` = `0xD895ECBA`: the stored page is consistent. The **stock** page with
  those 49 bytes and byte 3 = `00` also gives `0xD895ECBA`, and no file sent to this unit carried that word. So
  **the flash kept the unit's bytes and its old CRC word.**
- V300's page with those bytes and byte 3 = `00` gives `0x2C5EFB2E`, not `0xD895ECBA`: the 2026-11-27 fault (B:
  assumes the 11-27 flash kept the same bytes; that state was not read back).

Other pages, every byte read equals the file: `0xD7000` and `0xE4000-0xE8FFF` (all bytes V300 changes there, except
the CRC word of `0xE8000`, which was not read), and `0xC5000`, which V300 does not change (its first 1928 bytes and
its descriptor). The reads first skipped all-`0xFF` words as a precaution (the firmware counts corrected flash errors
and fails event 0x15 at 13); the last read of page `0xC6000` included them and caused no new fault record. The main
block was not read back; the start-up check passes it.

## 3. The fix

CRC-32 of a fixed-length input is affine over GF(2), so 4 free bytes can give it any value. The script solves the 32
linear equations (Gauss-Jordan; rank 32, so the bytes are unique) for 4 bytes at `0xC6D20` that make the CRC over
`[0xC6000, 0xC6FFC)` equal the stock page's `0xEF3C9E0C`, and writes that word at `0xC6FFC`. Result: `5f 62 10 33`.
Placement: L = the last non-`0xFF` byte below `0xC6FF0` in V300 (`0xC6CD1`, V300's private gain cell); the bytes go
at align16(L + 1) + 0x40. From `0xC6CD2` to `0xC6FEF` stock and V300 hold only `0xFF`.

Why it works for both kinds of unit: for any change d of bytes that V301 leaves at stock, crc(V301 page ⊕ d) =
crc(stock page ⊕ d). A unit that keeps its own bytes and word had a consistent page (stock ⊕ d) before the flash, so
the kept word is valid for the page it holds after V301. A unit that takes the whole page from the file gets a word
that matches by construction. Condition: no byte the unit keeps may be a byte V301 changes. That holds for the 50
positions seen on this unit (asserted in the script, offsets only); for other units it is not known.

## 4. An earlier observation in this kit that fits

`analysis-2020accord/lib/flash_eps_PD_4096.py`, the kit's older flasher:
- Its table `known_eps_versions`, entry `39990-TVA-A160`, expects **`0xD895ECBA`** for page `0xC6000`. Every other
  block in that entry equals this kit's stock file; this page does not (stock file: `0xEF3C9E0C`). So the A160 dump
  behind that table almost certainly had the same page as this unit (B: a CRC-32 match over 4092 bytes; that dump is
  not in the kit). The 49 bytes are then not unique to this unit; they look like a second factory version of the page.
- In `make_steer_to_zero_patch_mod` the direct write of the low-speed lockout cell `0xC62EA` (page `0xC6000`) is
  commented out with `# This will cause eps error`. That flasher writes code in the main block and tables in
  `0xE4000-0xE8FFF`, but nothing in pages `0xC5000` or `0xC6000`; where it needs another value from page `0xC6000`,
  it re-points the load to an existing cell. V300 writes `0xC62EA` (= 0).

## 5. Verification

- **Build (E):** the script's assertions include: V301 differs from V300 in exactly `0xC6D20-23` and `0xC6FFC-FF`;
  the page's last 16 bytes equal stock; all 50 blocks valid three ways (`walk_all_blocks`, `walk`, and the start-up
  order from `0xC4FF0`); the rwd keeps V300's headers byte for byte (`/` = A110, A160, A16A, A16B, A16C) and differs
  from V300's rwd only at the 8 cipher bytes and the byte sum. Two earlier independent builds gave the same bytes.
- **Reported by the builder, not included:** a scratch run of six mutations (target word, placement, two solver
  faults, an overlapping kept position, a wrong base file) caught all six. That test is not part of this
  contribution, and the review did not reproduce it.
- **Review (E, one reviewer, laptop only):** the kit's flasher, run against a recording stand-in, accepts the file
  for an ECU that reports `39990-TVA,A16C` without a force option; no code reads `0xC6D20-23` or its RAM copy
  `0xFA800D20-23` (byte scans for direct, tp-relative, r0-relative, `movhi`-pair and pointer forms; register-indirect
  access cannot be excluded by a scan).
- **On the car (E), 2026-11-28:** test build flashed, clean start (no new failure of event 0x15); read-back (§2).
  V301 flashed (no force option needed); restart in READY: id `39990-TVA,A16C`, no new failure, assist, no warning
  lights. openpilot (a fork that detects `39990-TVA,A16C` and sends angle commands) came up with angle control, no
  steering fault and no alert. Drive: 7 engagements, 482 s with lateral control active at 7.5–32.6 m/s, no steering
  fault while driving (one temporary flag of 0.1 s at standstill, 3.5 s after the start).

## 6. Not known, and limits

- **What keeps the bytes** (the bootloader during the update, or the application at the next start), and how it
  selects them. The bootloader was not read.
- **Which units keep them: not known.** Descriptor byte 3 is not a reliable sign. This unit has `00` and kept its
  bytes; the kit's A160 stock file (the author's dump) has `01`, and V300 flew on that car. But the kit's A340 stock
  file (`39990-TVA-A340`, revert rwd `0965a24c…`) also has `00` in page `0xC6000`, and V300-A340 REV 3, which changes
  that page and its word, ran with assist on a user's A340 car on 2026-11-16. The kit does not say whether that dump
  came from that car, and A340 is a different compile. Two 2019 A160 cars are known to lose assist after a build that
  changes page 0xC6000: this one with V300, and a 2019 Accord LX with the 2× build V37 (reported, not read back). §4
  suggests that at least one more A160 has this unit's page.
- V301 on a unit that takes the page from the file is valid by construction and passes every walk here, but has
  **not been flown on such a unit.**
- **The 2× build V37A and the A340 builds** also change page `0xC6000` (V37A: 33 data bytes and the word; V300-A340
  REV 4: for example `0xC61C0` and `0xC6E88`). The same fix might apply; each needs its own build, checks and test.
  **Not built and not tested here.** On A340 the forcing bytes must not touch `0xC6D28`, which must stay `0xFF` (the
  A340 DTC-0x49 mask reads it).
- Event 0x3B (no fault code, meaning not decoded) failed again after the first flash on 2026-11-28 and shows "failed
  in this power-up" since. No effect was seen.
- One car, one drive; engaged driving below 5 m/s was not exercised. Per the kit's STATE note (2026-11-17 box) a
  `TWAA1` car runs V300's lane with the stock DampAxis rows; this drive did not measure buzz.
- V300's private gain `0xC6CD0` = 5346 = 6 × 891; this unit's own scale is 888, so its 6× factor is 6.02 (0.3 %).
- A route cannot tell V301 from V300 by the id string (both `A16C`).
