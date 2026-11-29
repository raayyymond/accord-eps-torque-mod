# -*- coding: utf-8 -*-
r"""V301 -- V300 rev 2 + an 8-byte checksum fix in page 0xC6000, for EPS units that keep part of that page (and its old
CRC-32 word) across a flash.  No code byte changes.  F181 stays 39990-TVA,A16C.

STATUS: BUILT 2026-11-28.  FLOWN ON ONE CAR (a 2019 Accord Hybrid, EPS 39990-TVA-A160, variant key TWAA1): clean start,
assist, one 19-minute drive with 8 minutes engaged.  NOT flown on the kit author's car.  CONTRIBUTED BUILD: the analysis,
the fix and this script were made by Claude (an AI model by Anthropic) working with that car's owner, who did the
flashing and the driving.  Write-up with the evidence: studies/release/BUILD-V301-REPORT.md.

WHY
  On that unit plain V300 fails the application's start-up block check: event 0x15 detail 0x4007 (CRC mismatch at walk
  index 6 = page 0xC6000), code U3000-49, no assist.  A read-back of the flash showed that the unit keeps 49 data bytes
  of page 0xC6000, the descriptor byte 0xC6FF3 (00; the files have 01) and the page's OLD CRC-32 word 0xD895ECBA across
  an update, while it takes every byte where the file differs from stock.  V300 changes 46 data bytes of the page, so
  the kept word no longer matches the page.

THE FIX (vs V300: 8 image bytes, both runs in page 0xC6000)
  F1  4 bytes at 0xC6D20 (0xFF in stock and V300, inside the unused 0xFF run after the page's last data), computed by a
      linear solve so that zlib CRC-32 over [0xC6000, 0xC6FFC) equals the STOCK page's CRC 0xEF3C9E0C.  Expected
      5f 62 10 33.  Placement: L = last non-FF byte below 0xC6FF0 in V300 (0xC6CD1, the x6 private gain cell);
      forcing bytes at align16(L + 1) + 0x40.
  F2  the page's CRC word 0xC6FFC := the stock word 0xEF3C9E0C, so 0xC6FF0..0xC6FFF equals stock byte for byte.
  CRC-32 is affine over GF(2): for any change d of bytes that V301 leaves at stock, crc(V301 page ^ d) == crc(stock
  page ^ d).  The kept word was valid for the unit's page (stock page ^ d) before the flash, so it stays valid for the
  page the unit holds after V301.  On a unit that takes the whole page from the file, the word is the file's own and
  valid as well.  Condition: no byte the unit keeps is a byte V301 changes (asserted for the 50 positions seen on that
  unit; offsets only).

BASE -- V300 rev 2 exactly as the kit builds it.  ACCORD_V301_BASE selects how it is obtained:
  build (default)  call build_v300_tva.build(): needs the stock dump, the V299 image and the V38 rwd + plain image
                   under ACCORD_FIRMWARE_ROOT, as V300 itself does.
  rwd              read the V300 rev 2 rwd (V300's RWD_NAME, sha 42f562c0...) and the stock rwd
                   39990-TVA-A160-RECONSTRUCTED-v9b (sha 7ad6d49d..., == code.bin over [0x13000, 0x100000)) from RWD_DIR
                   and decode them.  For a checkout that has the released files but not the V299/V38 artifacts.  Image
                   bytes below 0x13000 are then 0xFF (no rwd carries them), so this mode writes the rwd only.
  Both give the same bytes over [0x13000, 0x100000) (the payload sha256 is asserted in both) and the same rwd.

KEPT FROM V300: every other byte; the rwd container (headers '#', '?', '/', '!', '&', '%' with '/' = A110, A160, A16A,
A16B, A16C) byte for byte; F181 39990-TVA,A16C.  The id letter is NOT advanced, against the kit's usual rule: forks
fingerprint 39990-TVA,A16C, and the rwd must stay byte-identical to the file that was flown.  A route therefore cannot
tell V301 from V300 by the id string.

Assertions (census in the stdout footer: S substantive / C constant / V vacuous-entailed / T tautological):
  (1) base: V300 rwd sha, V300 and stock payload sha, both CRC chains valid, F181 A16C
  (2) placement gives 0xC6D20; [L + 1, 0xC6FF0) is 0xFF in stock and V300; V300's 0xC6FF0..0xC6FFB == stock
  (3) the linear solve has rank 32 (unique) and gives 5f 62 10 33
  (4) page CRC == its word == the stock word; the page's last 16 bytes == stock
  (5) V301 XOR V300 == exactly 0xC6D20..23 + 0xC6FFC..FF; inside the page V301 XOR stock == V300's 46 data bytes + F1
  (6) every block checksum: walk_all_blocks 50/50, bootloader replay walk 49/49, start-up order from 0xC4FF0 50/50
  (7) the unit's 50 kept positions miss every changed byte; 64 seeded fills of them keep crc(V301 page) == crc(stock
      page) and crc(V300 page) != crc(stock page)
  (8) rwd: decodes back to the image; differs from V300's rwd only at the 8 cipher bytes and the byte sum; headers ==
      V300's; sha256 == 992abbc2...449f (the file flown on 2026-11-28)

FLASH IS GATED on the operator naming the file and the bus -- this script writes files only, guarded by
ACCORD_V301_WRITE=rwd.  Nothing here sends anything.
"""
import contextlib
import hashlib
import io
import os
import random
import struct
import sys
import zlib
from pathlib import Path

# ---- PATH BOOTSTRAP -- walk up to .pkgroot, then put the kit root and every code subfolder on the path
_d = Path(__file__).resolve()
while not (_d / ".pkgroot").exists() and _d != _d.parent:
    _d = _d.parent
for _p in [_d] + [p for p in _d.iterdir() if p.is_dir()]:
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
for _sub in ("builds", "lib", "model", "verify", "extract"):
    _q = _d / _sub
    if _q.is_dir():
        for _r in [_q] + [p for p in _q.iterdir() if p.is_dir()]:
            if str(_r) not in sys.path:
                sys.path.insert(0, str(_r))

os.environ.setdefault("ACCORD_FIRMWARE_ROOT", "C:/Users/dudei/Desktop/Projects/accord-firmwares")

import build_v300_tva as V300                                                         # noqa: E402
import build_vfourframe_tva as FF                                                     # noqa: E402
from encode_eps import encode_x31, parse_x31, build_decode_table, invert_table         # noqa: E402
from firmware_paths import plain_image_path, RWD_DIR                                  # noqa: E402
from verify_bootloader_crc import walk, walk_all_blocks                               # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

START, END = V300.START, V300.END
BASE_MODE = os.environ.get("ACCORD_V301_BASE", "build").strip().lower()
WRITE_MODE = os.environ.get("ACCORD_V301_WRITE", "").strip().lower()
MAX_PATH = 259

PAGE, PAGE_END = 0xC6000, 0xC7000
WORD = PAGE + 0xFFC                       # the page's CRC-32 word; the CRC covers [PAGE, WORD)
FORCE_AT = 0xC6D20
FORCE_BYTES = bytes.fromhex("5f621033")
STOCK_PAGE_CRC = 0xEF3C9E0C

V300_RWD_SHA = "42f562c069d39c877b66067fe56c6437c43b1609c48ffec8a83dc7303b8e7603"      # BUILD-V300-REPORT.md
V300_PAYLOAD_SHA = "aee9c7b4a5d4af68aab0a41df48c60c7201c5141c0b875ed103c5e51be638689"  # V300 image [0x13000, 0x100000)
STOCK_RWD_NAME = "39990-TVA-A160-RECONSTRUCTED-v9b-0x13000-0x100000.rwd"
STOCK_RWD_SHA = "7ad6d49d4a97b661693423bc5ad9f1a754e7f80523010491e9097708294dcfea"
STOCK_PAYLOAD_SHA = "727b0771f6ba800ef9ae68e6388f71dd28ae2069f289d6b4325ec33989c0ff56"  # == code.bin [0x13000, 0x100000)
V301_PAYLOAD_SHA = "2bb82a029dc9b06633d70c8d0c035dd9fd3b4eb3e8dd8d63fe547f7b895be920"
V301_RWD_SHA = "992abbc28311b828c424fbb087060f4190a659bb49013e13ccfc37a1beed449f"      # the file flown 2026-11-28
V301_IMG_SHA_FROM_RWD = "be97e06c037239d79da27c429bf96bac58b9e85adeae822d02fe0e878167558a"  # base = rwd (0xFF < 0x13000)

# Offsets from 0xC6000 where the 2019 unit's page differed from BOTH files after a flash (read-back 2026-11-28):
# 49 data bytes + descriptor byte 3.  Offsets only; the values are that unit's and are not needed here.
UNIT_KEPT_OFFSETS = (0x060, 0x064, 0x065, 0x068, 0x069, 0x13A, 0x14A, 0x14B, 0x14E, 0x14F, 0x150, 0x151, 0x152, 0x153,
                     0x33E, 0x340, 0x341, 0x342, 0x346, 0x348, 0x354, 0x360, 0x361, 0x368, 0x46C, 0x87E, 0x87F, 0x884,
                     0x886, 0x888, 0x88A, 0x8A0, 0x8A1, 0x8A4, 0x8A6, 0x8A8, 0x8AA, 0x8AC, 0x8AE, 0x8C2, 0x8C3, 0x8C6,
                     0x8C8, 0x8CA, 0x8CB, 0x8CC, 0x8CE, 0x8CF, 0x8D0, 0xFF3)

TAG = "V301-RELEASE.REV2BASE-C6PAGE.STOCKCRC-FORCE4.C6D20-A16C"      # no "V300" in it: V300's write guard globs *V300*
IMG_NAME = f"_v301_{TAG}_plain_image.bin"
RWD_NAME = f"39990-TVA,A160-{TAG}-0x{START:X}-0x{END:X}.rwd"


def sha(b):
    return hashlib.sha256(bytes(b)).hexdigest()


def crc32(b):
    return zlib.crc32(bytes(b)) & 0xFFFFFFFF


def u32(b, a):
    return struct.unpack_from("<I", b, a)[0]


def solve_crc_bytes(buf, pos, lo, hi, target):
    """The 4 bytes x for buf[pos:pos+4] that make crc32(buf[lo:hi]) == target.  zlib's CRC-32 of a fixed-length input is
    affine over GF(2) in the input bits: crc(x) = crc(0) ^ M.x for the 32 bits at pos.  Column i of M = crc(bit i set)
    ^ crc(0).  Solve M.x = target ^ crc(0) by Gauss-Jordan elimination.  Returns (x, rank); rank 32 = x is unique."""
    b = bytearray(buf)

    def f(v):
        b[pos:pos + 4] = v.to_bytes(4, "little")
        return crc32(b[lo:hi])
    c0 = f(0)
    cols = [f(1 << i) ^ c0 for i in range(32)]
    rhs = target ^ c0
    rows = [sum(((cols[i] >> j) & 1) << i for i in range(32)) | (((rhs >> j) & 1) << 32) for j in range(32)]
    rank, pivots = 0, []
    for c in range(32):
        p = next((r for r in range(rank, 32) if (rows[r] >> c) & 1), None)
        if p is None:
            continue
        rows[rank], rows[p] = rows[p], rows[rank]
        for r in range(32):
            if r != rank and (rows[r] >> c) & 1:
                rows[r] ^= rows[rank]
        pivots.append((c, rank))
        rank += 1
    if any((rows[r] >> 32) & 1 for r in range(rank, 32)):
        raise SystemExit("CRC solve: no solution")
    x = 0
    for c, r in pivots:
        x |= ((rows[r] >> 32) & 1) << c
    return x.to_bytes(4, "little"), rank


def startup_order(img):
    """The application blocks in the order of the start-up block check (FUN_0005C5FE; event 0x15).  From the descriptor
    at 0xC4FF0 each 16-byte descriptor holds (+6) the next page, (+8) the start page, (+10) the page count, (+12) the CRC
    word of [start << 12, (start + count) << 12 - 4).  Checked here, a subset of the check's structural rules: the word
    sits at the block end, next == 0 or next >= start + count, word != 0xFFFFFFFF.  Returns ([(s, e, word, crc)], error)."""
    d, out = 0xC4FF0, []
    while len(out) < 64:
        nxt, st, cnt, word = struct.unpack_from("<HHHI", img, d + 6)
        s, e = st << 12, ((st + cnt) << 12) - 4
        if e != d + 12 or not (nxt == 0 or nxt >= st + cnt) or word == 0xFFFFFFFF:
            return out, f"bad descriptor at 0x{d:05X}"
        out.append((s, e, word, crc32(img[s:e])))
        if nxt == 0:
            return out, None
        d = (nxt << 12) - 0x10
    return out, "chain longer than 64"


def load_base(R, dec):
    """V300 rev 2 and stock as full 1 MiB images, and V300's rwd."""
    ck = R.check
    if BASE_MODE == "build":
        try:
            r = V300.build(quiet=True)
        except FileNotFoundError as e:
            raise SystemExit(f"V300's inputs are not under ACCORD_FIRMWARE_ROOT ({e.filename}).  Set "
                             "ACCORD_V301_BASE=rwd to start from the V300 rev 2 rwd instead.")
        ck(r["rwd_sha"] == V300_RWD_SHA, f"V300 rev 2 built by build_v300_tva.build(): rwd sha256 == {V300_RWD_SHA[:16]}...",
           "S")
        return bytearray(r["code"]), bytes(r["stock"]), bytes(r["rwd"])
    if BASE_MODE != "rwd":
        raise SystemExit("ACCORD_V301_BASE must be 'build' or 'rwd'")

    def payload(name, want):
        raw = Path(RWD_DIR, name).read_bytes()
        ck(sha(raw) == want, f"{name[:40]}...: sha256 == {want[:16]}...", "S")
        FF.assert_x31_checksum(raw, name)
        info = parse_x31(raw)
        ck(info["blocks"] == [{"start": START, "length": END - START}], "one block 0x13000..0x100000", "C")
        return raw, b"\xff" * START + bytes(info["encs"][0]).translate(dec)
    v300_rwd, v300 = payload(V300.RWD_NAME, V300_RWD_SHA)
    _, stock = payload(STOCK_RWD_NAME, STOCK_RWD_SHA)
    return bytearray(v300), stock, v300_rwd


def build(quiet=False):
    R = V300.Run(quiet)
    ck, say = R.check, R.say
    say("=" * 118)
    say("  V301 -- V300 rev 2 + the page-0xC6000 checksum fix (4 forcing bytes at 0xC6D20, CRC word = stock); no code byte.")
    say(f"         base = {BASE_MODE}")
    say("=" * 118)
    dec = build_decode_table(FF.V9B["keys"], FF.V9B["ops"])

    say("\n  [1] BASE")
    v300, stock, v300_rwd = load_base(R, dec)
    ck(len(v300) == len(stock) == END, "both images are 1 MiB", "C")
    ck(sha(v300[START:END]) == V300_PAYLOAD_SHA, f"V300 payload [0x13000,0x100000) sha256 == {V300_PAYLOAD_SHA[:16]}...", "S")
    ck(sha(stock[START:END]) == STOCK_PAYLOAD_SHA, f"stock payload sha256 == {STOCK_PAYLOAD_SHA[:16]}... (code.bin == stock rwd)",
       "S")
    ck(V300.qwalk(walk_all_blocks, stock) == 0 and V300.qwalk(walk_all_blocks, bytes(v300)) == 0,
       "stock and V300 CRC chains 50/50 (with base = rwd this also checks the cipher table)", "V")
    ck(bytes(v300[0x13100:0x1310E]) == V300.VSTR_REL, f"V300 F181 == {V300.VSTR_REL.decode()}", "V")

    say("\n  [2] PAGE 0xC6000 before the fix")
    ck(crc32(stock[PAGE:WORD]) == u32(stock, WORD) == STOCK_PAGE_CRC, f"stock page: CRC == its word == 0x{STOCK_PAGE_CRC:08X}",
       "S")
    w300 = u32(v300, WORD)
    ck(crc32(v300[PAGE:WORD]) == w300 != STOCK_PAGE_CRC, f"V300 page: CRC == its word 0x{w300:08X} (not the stock word)", "V")
    ck(bytes(v300[PAGE + 0xFF0:WORD]) == bytes(stock[PAGE + 0xFF0:WORD]),
       "V300's descriptor bytes 0xC6FF0..0xC6FFB == stock (only the word differs)", "S")
    last = max(a for a in range(PAGE, PAGE + 0xFF0) if v300[a] != 0xFF)
    at = ((last + 1 + 15) & ~15) + 0x40
    ck(at == FORCE_AT, f"placement: last non-FF byte below 0xC6FF0 in V300 = 0x{last:05X}; align16(L + 1) + 0x40 = "
       f"0x{at:05X} == 0x{FORCE_AT:05X}", "S")
    ck(all(stock[a] == 0xFF and v300[a] == 0xFF for a in range(last + 1, PAGE + 0xFF0)),
       f"[0x{last + 1:05X}, 0xC6FF0) is 0xFF in stock and in V300 (the forcing bytes overwrite 0xFF only)", "S")

    say("\n  [3] APPLY")
    force, rank = solve_crc_bytes(v300, at, PAGE, WORD, STOCK_PAGE_CRC)
    ck(rank == 32, "linear solve: rank 32, the 4 bytes are unique", "S")
    ck(force == FORCE_BYTES, f"forcing bytes {force.hex(' ')} == {FORCE_BYTES.hex(' ')}", "C")
    img = bytearray(v300)
    img[at:at + 4] = force
    struct.pack_into("<I", img, WORD, STOCK_PAGE_CRC)

    say("\n  [4] PAGE 0xC6000 after the fix")
    ck(crc32(img[PAGE:WORD]) == u32(img, WORD) == STOCK_PAGE_CRC,
       f"CRC-32 over [0xC6000, 0xC6FFC) == its word == the stock word 0x{STOCK_PAGE_CRC:08X}", "S")
    ck(bytes(img[PAGE + 0xFF0:PAGE_END]) == bytes(stock[PAGE + 0xFF0:PAGE_END]), "the page's last 16 bytes == stock", "S")
    d300 = [a for a in range(END) if img[a] != v300[a]]
    ck(d300 == list(range(at, at + 4)) + list(range(WORD, WORD + 4)),
       f"V301 XOR V300 == exactly 0x{at:05X}..0x{at + 3:05X} + 0xC6FFC..0xC6FFF ({len(d300)} bytes)", "S")
    in_page = [a for a in range(PAGE, PAGE_END) if img[a] != stock[a]]
    v300_data = [a for a in range(PAGE, WORD) if v300[a] != stock[a]]
    ck(len(v300_data) == 46 and in_page == sorted(v300_data + list(range(at, at + 4))),
       f"inside the page V301 XOR stock == V300's {len(v300_data)} data bytes + the 4 forcing bytes ({len(in_page)})", "S")

    say("\n  [5] EVERY BLOCK CHECKSUM")
    ck(V300.qwalk(walk_all_blocks, bytes(img)) == 0, "CRC chain 50/50 (walk_all_blocks)", "S")
    ck(V300.qwalk(walk, bytes(img)) == 0, "bootloader CRC replay 49/49 (walk, NRC 0x72 predictor)", "S")
    order, err = startup_order(bytes(img))
    ck(err is None and len(order) == 50 and all(w == c for s, e, w, c in order) and order[2][:2] == (PAGE, WORD),
       f"start-up order from 0xC4FF0: {len(order)} blocks, structure + CRC valid, position 2 = page 0xC6000 ({err})", "S")

    say("\n  [6] THE UNIT THAT KEEPS PART OF THE PAGE")
    kept = [PAGE + o for o in UNIT_KEPT_OFFSETS]
    ck(len(set(kept)) == 50 and all(PAGE <= a < WORD for a in kept) and not set(kept) & set(in_page),
       "the 50 positions that unit kept lie inside the CRC range and none is a byte V301 changes", "S")
    rnd = random.Random(301)
    same301 = differ300 = True
    for _ in range(64):
        fill = [rnd.randrange(256) for _ in kept]

        def crc_with(src):
            page = bytearray(src[PAGE:WORD])
            for a, v in zip(kept, fill):
                page[a - PAGE] = v
            return crc32(page)
        ref = crc_with(stock)
        same301 &= crc_with(img) == ref
        differ300 &= crc_with(v300) != ref
    ck(same301 and differ300, "64 seeded fills of those positions: crc(V301 page) == crc(stock page) every time, "
       "crc(V300 page) != it every time (entailed by [4] and CRC linearity)", "V")

    say("\n  [7] .rwd (V300's container, payload re-encrypted)")
    info = parse_x31(v300_rwd)
    rwd = encode_x31(info["headers"], info["blocks"], [bytes(img[START:END]).translate(invert_table(dec))])
    FF.assert_x31_checksum(rwd, "V301 output")
    back = parse_x31(rwd)
    ck(bytes(back["encs"][0]).translate(dec) == bytes(img[START:END]), "the rwd decodes back to the image [0x13000,0x100000)",
       "S")
    hl = info["payload_start"]
    ck(back["payload_start"] == hl and rwd[:hl] == v300_rwd[:hl], "the rwd headers == V300's, byte for byte", "S")
    parts = [v for t, vv in info["headers"] if t == b"/" for v in vv]
    ck(parts == [V300.VSTR_A110, V300.VSTR_A160, V300.VSTR_A16A, V300.VSTR_A16B, V300.VSTR_REL],
       f"'/' lists {[p.decode() for p in parts]}", "V")
    fdiff = [i for i in range(len(rwd) - 4) if rwd[i] != v300_rwd[i]]
    exp = [hl + 130 * ((a - START) // 128) + 2 + (a - START) % 128 for a in d300]
    ck(len(rwd) == len(v300_rwd) and fdiff == exp,
       f"the rwd differs from V300's only at the 8 cipher bytes {[hex(i) for i in fdiff]} and the byte sum", "S")
    ck(bytes(img[0x13100:0x1310E]) == V300.VSTR_REL, f"F181 == {V300.VSTR_REL.decode()} (unchanged)", "V")
    img_sha, rwd_sha = sha(img), sha(rwd)
    ck(sha(img[START:END]) == V301_PAYLOAD_SHA, f"payload sha256 == {V301_PAYLOAD_SHA[:16]}...", "C")
    if BASE_MODE == "rwd":
        ck(img_sha == V301_IMG_SHA_FROM_RWD, f"image sha256 == {V301_IMG_SHA_FROM_RWD[:16]}... (0xFF below 0x13000)", "C")
    ck(rwd_sha == V301_RWD_SHA, f"rwd sha256 == {V301_RWD_SHA[:16]}... (the file flown 2026-11-28)", "C")
    out_i, out_r = Path(plain_image_path(IMG_NAME)), Path(RWD_DIR, RWD_NAME)
    ck(len(str(out_i)) <= MAX_PATH and len(str(out_r)) <= MAX_PATH,
       f"both output paths fit {MAX_PATH} chars (image {len(str(out_i))}, rwd {len(str(out_r))})", "C")

    say("\n" + "=" * 118)
    say(f"  image SHA256 {img_sha}  (base = {BASE_MODE})")
    say(f"  .rwd  SHA256 {rwd_sha}")
    say(f"  V301 vs V300 {len(d300)} B in 1 CRC block (0xC6000)   |   page 0xC6000 vs stock {len(in_page)} B")
    say(f"  {R.ok}/{R.n} assertions -- census: {R.census['S']} substantive, {R.census['C']} constant-checks, "
        f"{R.census['V']} vacuous/entailed, {R.census['T']} tautological")
    say("=" * 118)
    return dict(code=bytes(img), rwd=rwd, img_sha=img_sha, rwd_sha=rwd_sha, run=R, forcing=force, at=at)


def main():
    r = build()
    out_img, out_rwd = Path(plain_image_path(IMG_NAME)), Path(RWD_DIR, RWD_NAME)
    if WRITE_MODE != "rwd":
        print("\n      NOT WRITTEN -- set ACCORD_V301_WRITE=rwd to emit the files.")
        return r
    print("\n  [8] WRITE -- guarded, re-hashed after")
    others = [p for p in Path(RWD_DIR).glob("*V301*") if p.name != RWD_NAME]
    if others:
        raise SystemExit(f"WRITE GUARD: another V301 rwd exists: {[p.name for p in others]}")
    files = [(out_rwd, r["rwd"], r["rwd_sha"])]
    if BASE_MODE == "build":
        files.append((out_img, r["code"], r["img_sha"]))
    else:
        print("      image NOT written: with base = rwd its bytes below 0x13000 are 0xFF, not the dump's")
    for path, data, want in files:
        if path.exists():
            assert sha(path.read_bytes()) == want, f"existing file differs: {path}"
            print(f"      [PASS] already on disk and matches: {path}")
        else:
            with open(path, "xb") as fh:
                fh.write(data)
            assert sha(path.read_bytes()) == want
            print(f"      [PASS] written: {path}")
    return r


if __name__ == "__main__":
    main()
