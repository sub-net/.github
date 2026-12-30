#!/usr/bin/env python3
"""Generate 1280x640 sub-net.at-style GitHub Social Preview cards (no volatile stats)."""
import argparse
import os
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LOGO = os.path.join(REPO_ROOT, "profile", "logo-dark-800.png")
DEFAULT_OUT = os.path.join(REPO_ROOT, "out", "social-previews")

def _find_font(candidates):
    for p in candidates:
        p = os.path.expanduser(p)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"JetBrains Mono font not found in: {candidates}")

F_BOLD = _find_font([
    "~/.local/share/fonts/JetBrainsMonoNerd/JetBrainsMonoNerdFontMono-Bold.ttf",
    "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf",
    "/usr/share/fonts/opentype/jetbrains-mono/JetBrainsMono-Bold.otf",
])
F_MED = _find_font([
    "~/.local/share/fonts/JetBrainsMonoNerd/JetBrainsMonoNerdFontMono-Medium.ttf",
    "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf",
    "/usr/share/fonts/opentype/jetbrains-mono/JetBrainsMono-Medium.otf",
])
F_REG = _find_font([
    "~/.local/share/fonts/JetBrainsMonoNerd/JetBrainsMonoNerdFontMono-Regular.ttf",
    "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf",
    "/usr/share/fonts/opentype/jetbrains-mono/JetBrainsMono-Regular.otf",
])

# Exact sub-net.at palette
BG    = (6, 10, 13)      # #060a0d --bg
CARD  = (20, 30, 40)     # #141e28 --card
TILE  = (8, 12, 16)      # #080c10 --tile
TEXT  = (203, 218, 230)  # #cbdae6 --text
MUTED = (157, 165, 174)  # #9da5ae --muted
LINE  = (115, 107, 94)   # #736b5e --line
DIM   = (110, 118, 129)  # #6e7681 --dim
GREEN = (39, 174, 96)    # #27ae60 --green
LED   = (63, 185, 80)    # #3fb950 --led
CYAN  = (70, 195, 205)   # #46c3cd --cyan
GOLD  = (214, 186, 92)   # #d6ba5c --gold

NO_LIGA = ["-liga", "-calt", "-dlig"]
COLOR_MAP = {
    "green": GREEN, "text": TEXT, "muted": MUTED, "line": LINE,
    "dim": DIM, "cyan": CYAN, "gold": GOLD,
}

# Every schematic line strictly 35 cells wide; ZERO volatile benchmark stats.
CARDS = [
    # --- chaOS stack (8) ---
    {
        "repo": "chaOS",
        "cat": "RING-0 RUST UNIKERNEL",
        "desc": "Modular bare-metal #![no_std] Rust unikernel OS with compile-time feature selection.",
        "tiles": [("NO_STD", "PVH + UEFI"), ("IPV6+VFIO", "native"), ("NVDIMM", "ACPI NFIT")],
        "art": [
            ("┌──[ RING-0 KERNEL ]──────────────┐", "green"),
            ("│  no Linux   no libc   no user   │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  PVH / UEFI  ──▶  SMP + IDT     │", "text"),
            ("│       │                         │", "dim"),
            ("│  ┌────┴───────┬──────────┐      │", "dim"),
            ("│  ▼            ▼          ▼      │", "green"),
            ("│ [IPv6]     [VFIO]     [NVDIMM]  │", "text"),
            ("│  virtio     PCIe       ACPI     │", "muted"),
            ("└─────────────────────────────────┘", "line"),
            ("  target: x86_64-unknown-none      ", "cyan"),
        ],
    },
    {
        "repo": "chaOS-sn-mc-blackwell",
        "cat": "RING-0 GPU LLM ENGINE",
        "desc": "Bare-metal Blackwell GB202 LLM & vision inference. No Linux guest. No CUDA. No Python.",
        "tiles": [("GB202", "sm_120a"), ("PAGEDKV", "COW cache"), ("DFLASH-2", "Ring-0 ViT")],
        "art": [
            ("┌──[ GB202 / SM_120A ]────────────┐", "green"),
            ("│  PCIe VFIO  (bare-metal Ring-0) │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [Prompt] ──▶ [PagedKV COW]     │", "text"),
            ("│                     │           │", "dim"),
            ("│                     ▼           │", "green"),
            ("│  [SKED QMD] ──▶ [DFlash-2]      │", "text"),
            ("│   NVFP4/QSA      draft tree     │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  HTTP /v1/chat  +  /metrics     │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaOS-sn-mc-ampere",
        "cat": "RING-0 GPU LLM ENGINE",
        "desc": "Bare-metal NVIDIA Ampere GA102 inference module on chaOS. No Linux. No CUDA. No Python.",
        "tiles": [("GA102", "sm_86"), ("NVFP4", "CHGL4NV4"), ("DFLASH-2", "Ring-0 ViT")],
        "art": [
            ("┌──[ GA102 / SM_86 ]──────────────┐", "green"),
            ("│  RTX 3090 / 3080  (PCIe VFIO)   │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [GSP-RM] ──▶ [QMD + MMU]       │", "text"),
            ("│                     │           │", "dim"),
            ("│                     ▼           │", "green"),
            ("│  [NVFP4 Weights] + [MpFA KV]    │", "text"),
            ("│   Basalt Q2         SWA+Global  │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  DFlash-2  +  Host DDR5 spill   │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaOS-sn-mc-battlemage",
        "cat": "RING-0 GPU COMPUTE",
        "desc": "Bare-metal Intel Arc Pro B70 / Battlemage (BMG-G31 / Xe2-HPG) module on Proxmox VE.",
        "tiles": [("BMG-G31", "Xe2-HPG"), ("XMX GEMM", "zero spill"), ("ZEBin", "Ring-0 VFIO")],
        "art": [
            ("┌──[ BMG-G31 / XE2-HPG ]──────────┐", "green"),
            ("│  Intel Arc Pro B70  (Ring-0)    │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [XMX GEMM]     256-GRF FP16    │", "text"),
            ("│  [W8A16 GEMV]   XMX VNNI        │", "text"),
            ("│  [FlashAttn]    2 MiB PagedKV   │", "muted"),
            ("│  [RMSNorm+RoPE] fused SIMD16    │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  0 B spills  ·  0 scratch bufs  │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaOS-anubis",
        "cat": "RING-0 ANTI-BOT GATE",
        "desc": "PVH unikernel Proof-of-Work gate: HAProxy SPOE v2.0, raw L2 replay ring, NVDIMM reload.",
        "tiles": [("SPOE V2.0", "HAProxy"), ("L2 0X88B5", "replay ring"), ("ED25519", "hot policy")],
        "art": [
            ("┌──[ SPOE v2.0 PoW GATE ]─────────┐", "green"),
            ("│  HAProxy ───▶ [chaOS-anubis]    │", "text"),
            ("├─────────────────────────────────┤", "line"),
            ("│  Ed25519 / HMAC  ───▶  PASS     │", "green"),
            ("│  Invalid PoW     ───▶  DROP     │", "muted"),
            ("│       │                         │", "dim"),
            ("│  ┌────┴────────────────┐        │", "dim"),
            ("│  ▼                     ▼        │", "green"),
            ("│ [L2 0x88B5]     [virtio-pmem]   │", "text"),
            ("│  replay ring     hot reload     │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaOS-kv",
        "cat": "RING-0 KV STORE",
        "desc": "Ring-0 IPv6 RESP2 (Redis-compatible) in-memory and NVDIMM-persistent key-value store.",
        "tiles": [("RESP2", "Redis wire"), ("IPV6", "Ring-0 NIC"), ("NVDIMM", "persistent")],
        "art": [
            ("┌──[ RING-0 RESP2 KV ]────────────┐", "green"),
            ("│  IPv6 TCP  ───▶  [chaOS-kv]     │", "text"),
            ("├─────────────────────────────────┤", "line"),
            ("│  GET / SET / DEL / EXPIRE       │", "text"),
            ("│  PING / INFO / pipelining       │", "muted"),
            ("│       │                         │", "dim"),
            ("│  ┌────┴────────────────┐        │", "dim"),
            ("│  ▼                     ▼        │", "green"),
            ("│ [In-Memory]     [ACPI NVDIMM]   │", "text"),
            ("│  zero-copy       durable log    │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaos-llm-bench",
        "cat": "LLM BENCH & PARITY",
        "desc": "Zero-dependency OpenAI-compatible LLM benchmark, power telemetry, and parity kit.",
        "tiles": [("STDLIB", "Python 3.11"), ("PARITY", "prefix+math"), ("TELEMETRY", "tok/s/W")],
        "art": [
            ("┌──[ BENCH + PARITY HARNESS ]─────┐", "green"),
            ("│  zero pip deps (stdlib only)    │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  cold-start   ──▶  TTFT / TPOT  │", "text"),
            ("│  concurrency  ──▶  matrix sweep │", "text"),
            ("│  power + VRAM ──▶  tok/s/W      │", "muted"),
            ("│  det. parity  ──▶  math + code  │", "text"),
            ("│  prefix-cache ──▶  SWA boundary │", "cyan"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  compare base.json cand.json    │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "chaOS-ansible-snippets",
        "cat": "CHAOS DEPLOY OPS",
        "desc": "Sanitized IPv6-first Ansible snippets for UEFI HTTP boot, Proxmox VFIO, NVDIMM & PVH.",
        "tiles": [("IPV6-FIRST", "RFC 5970"), ("PROXMOX", "VFIO + PVH"), ("NVDIMM", "ivshmem")],
        "art": [
            ("┌──[ ANSIBLE PLAYBOOKS ]──────────┐", "green"),
            ("│  IPv6-first  ·  sanitized MIT   │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  ├─ uefi-ipv6-http-pxe-boot.yml │", "text"),
            ("│  ├─ proxmox-vfio.yml            │", "text"),
            ("│  ├─ proxmox-nvdimm.yml          │", "text"),
            ("│  ├─ proxmox-ivshmem.yml         │", "text"),
            ("│  └─ proxmox-chaos-vm.yml        │", "green"),
            ("├─────────────────────────────────┤", "line"),
            ("│  Kea DHCPv6 · radvd · nginx     │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    # --- Sub-Algo stack (8) ---
    {
        "repo": "SubWindSplat",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Bit-exact lossless random-seek Gaussian splat codec (WSP2-WSP6) & AtlasLC 3DGS (WSA1).",
        "tiles": [("BIT-EXACT", "WSP2-WSP6"), ("ATLASLC", "3DGS WSA1"), ("NO_STD", "WASM + WGSL")],
        "art": [
            ("┌──[ WSP2..WSP6 / WSA1 ]──────────┐", "green"),
            ("│  SHA-256 bit-exact random seek  │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [Keyframe] + [Delta] = Frame   │", "text"),
            ("│     (O(1) 2-read seek)          │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  [no_std] [C99] [WASM] [WGSL]   │", "text"),
            ("│   ruzstd   FFI   web    GPU     │", "muted"),
            ("└─────────────────────────────────┘", "line"),
            ("  pure Rust  ·  zero C wrappers    ", "cyan"),
        ],
    },
    {
        "repo": "SubMeshPack",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Pure-Rust SMP4 codec for GLB meshes & full glTF 2.0 scenes. Zero C codec wrappers.",
        "tiles": [("SMP4", "crack-free"), ("RECOIL", "rANS"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ SMP4 WIRE PIPELINE ]─────────┐", "green"),
            ("│  GLB / glTF 2.0  ───▶  SMP4     │", "text"),
            ("├─────────────────────────────────┤", "line"),
            ("│  quantized POS  (global grid)   │", "text"),
            ("│  octahedral unit normals        │", "muted"),
            ("│  meshlet triangle strips        │", "text"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  [Recoil rANS + BP128 + VByte]  │", "text"),
            ("│   #![forbid(unsafe_code)]       │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "SubGridPack",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Error-bounded 2D scientific raster & DEM codec with progressive tiled & ROI decode.",
        "tiles": [("SGP1", "STZ spline"), ("ROI DECODE", "progressive"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ SGP1 RASTER CODEC ]──────────┐", "green"),
            ("│  3-level STZ cubic-spline       │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  L1 (4x) ──▶ L2 (2x) ──▶ L3     │", "text"),
            ("│  Lorenzo     cubic       full   │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  NoData mask + |x-x_hat| <= eb  │", "text"),
            ("│  [Recoil 4-way rANS + I/P]      │", "text"),
            ("│   #![forbid(unsafe_code)]       │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "SubDepthPack",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Lossless & bounded-quantization SIMD codec for 16-bit RGB-D, thermal & LiDAR frames.",
        "tiles": [("SDP1", "16-bit u16"), ("MED + PFOR", "Recoil rANS"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ SDP1 DEPTH / LIDAR ]─────────┐", "green"),
            ("│  RGB-D · Thermal · LiDAR u16    │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  zero-bitmask separation        │", "text"),
            ("│  adaptive I/P scanline pred     │", "text"),
            ("│  MED_2D  /  HORIZ_DELTA         │", "muted"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  ZigZag ──▶ [SIMD_PFOR | rANS]  │", "text"),
            ("│   CRC32C header  ·  metric SI   │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "SubSeriesPack",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Bit-exact IEEE-754 streaming decimal-XOR (DeXOR) & seekable block telemetry codec.",
        "tiles": [("SSP1", "DeXOR f64"), ("SEEKABLE", "O(log B)"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ SSP1 STREAMING DeXOR ]───────┐", "green"),
            ("│  100% IEEE-754 to_bits() exact  │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  decimal-space prefix align     │", "text"),
            ("│  delta-of-delta UTC ms stamps   │", "text"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  [Block Directory + CRC-32C]    │", "text"),
            ("│   min/max overview · range seek │", "muted"),
            ("│   #![forbid(unsafe_code)]       │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "SubRowAlign",
        "cat": "SUB-ALGO · FIELD ROBOTICS",
        "desc": "Gap-tolerant orchard & row-crop trunk registration in metric ENU for degraded GNSS.",
        "tiles": [("RANSAC+DTW", "gap-safe"), ("METRIC ENU", "no WGS84"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ ROW-SLOT REGISTRATION ]──────┐", "green"),
            ("│  RTK-degraded field robotics    │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  surveyed:  o───o───o───o───o   │", "muted"),
            ("│  detected:  ●───●   x───●───●   │", "green"),
            ("│       │                         │", "dim"),
            ("│       ▼                         │", "green"),
            ("│  RANSAC ──▶ DTW ──▶ Cascade     │", "text"),
            ("│  replants · missing · drift     │", "muted"),
            ("│   #![forbid(unsafe_code)]       │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "SubVoxelCrown",
        "cat": "SUB-ALGO · NO_STD RUST",
        "desc": "Sparse 8x8x8 bitmask canopy voxelizer for Effective Volume, LAI, GICP & 3D DDA rays.",
        "tiles": [("BRICK64", "8x8x8 grid"), ("FAST GICP", "DDA rays"), ("NO_STD", "SIMD + WGSL")],
        "art": [
            ("┌──[ SVC1 BRICK64: [u64; 8] ]─────┐", "green"),
            ("│  Morton-indexed sparse canopy   │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│      .oO8Oo.     /  DDA ray     │", "green"),
            ("│     o8888888o   /               │", "green"),
            ("│      'o888o'   /   EV + LAI     │", "text"),
            ("│         │     /    caliper      │", "muted"),
            ("│         │          spray map    │", "muted"),
            ("└─────────────────────────────────┘", "line"),
            ("  AVX2 / NEON / simd128 / WGSL     ", "cyan"),
        ],
    },
    {
        "repo": "SubPathPlan",
        "cat": "SUB-ALGO · FIELD ROBOTICS",
        "desc": "Slope-energy & battery-aware orchard coverage and headland-turn planner over DEMs.",
        "tiles": [("CARP", "sorties"), ("DEM SLOPE", "roll guard"), ("NO_STD", "C99 + WASM")],
        "art": [
            ("┌──[ COVERAGE ROUTE PLANNER ]─────┐", "green"),
            ("│  row graphs + DEM + dock SoC    │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│    ┌────▶────┐   ┌────▶────┐    │", "green"),
            ("│    │  row 1  │   │  row 3  │    │", "text"),
            ("│  [DOCK]◀─────┴───┘         ▼    │", "cyan"),
            ("│  terramechanics uphill/downhill │", "muted"),
            ("│  cross-slope hazard + headlands │", "muted"),
            ("│   #![forbid(unsafe_code)]       │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "llm-benchmark",
        "cat": "AI MODEL BENCHMARKS",
        "desc": "Reproducible head-to-head shootouts between self-hosted LLMs, VLMs, and classifiers.",
        "tiles": [("SELF-HOSTED", "LLMs + VLMs"), ("REPEATABLE", "raw traces"), ("OPEN WEIGHT", "local GPUs")],
        "art": [
            ("┌──[ MODEL SHOOTOUT SUITE ]───────┐", "green"),
            ("│  LLMs · VLMs · Classifiers      │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [Fixed Prompts] ──▶ [Runners]  │", "text"),
            ("│                         │       │", "dim"),
            ("│                         ▼       │", "green"),
            ("│  accuracy · latency · VRAM      │", "text"),
            ("│  reproducible raw JSON + diff   │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    {
        "repo": "reasoning-language",
        "cat": "REASONING BENCHMARKS",
        "desc": "Reasoning-language benchmarks across natural languages, dense notation & 32 media.",
        "tiles": [("COT MEDIA", "32 formats"), ("SYMBOLIC", "dense math"), ("OPEN WEIGHT", "reproducible")],
        "art": [
            ("┌──[ LANGUAGE OF THOUGHT ]────────┐", "green"),
            ("│  natural · symbolic · 32 media  │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [Task Suite] ──▶ [CoT Medium]  │", "text"),
            ("│                         │       │", "dim"),
            ("│                         ▼       │", "green"),
            ("│  tokens · accuracy · failure    │", "text"),
            ("│  cross-lingual & dense notation │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
    # --- Embedded & Research (2) ---
    {
        "repo": "argus-rl",
        "cat": "CLEANROOM EMBEDDED RUST",
        "desc": "Cleanroom Rust IP camera daemon for Novatek NT98566 / Reolink RLC-820A (ARMv7).",
        "tiles": [("ZERO BLOAT", "std + libc"), ("RTSP+JPEG", "H.265 + AAC"), ("ATOMIC OTA", "mtd9 UBI")],
        "art": [
            ("┌──[ ARMv7 / NT98566 ]────────────┐", "green"),
            ("│  std + libc only (zero bloat)   │", "muted"),
            ("├─────────────────────────────────┤", "line"),
            ("│  dlopen(libhdal.so)             │", "text"),
            ("│    ├──▶ /main  H.265 + AAC      │", "green"),
            ("│    ├──▶ /sub   H.264 stream     │", "text"),
            ("│    ├──▶ /snapshot.jpg  HW JPEG  │", "text"),
            ("│    └──▶ /api/v1/ota/pak  mtd9   │", "cyan"),
            ("└─────────────────────────────────┘", "line"),
            ("  board: IPC_56064M8MP (RLC-820A)  ", "muted"),
        ],
    },
    {
        "repo": "superconductor",
        "cat": "COMPUTATIONAL PHYSICS",
        "desc": "First-principles PBE+U (Quantum ESPRESSO) & multiorbital Matsubara FLEX code and data.",
        "tiles": [("QE PBE+U", "DFT relax"), ("FLEX", "Matsubara"), ("ZENODO", "provenance")],
        "art": [
            ("┌──[ BILAYER NICKELATE PIPELINE ]─┐", "green"),
            ("│  La(1+y)Ba(2-y)Ni2O5F2          │", "cyan"),
            ("├─────────────────────────────────┤", "line"),
            ("│  [QE PBE+U] ──▶ [Wannier90]     │", "text"),
            ("│   hull + phonons  downfolding   │", "muted"),
            ("│                       │         │", "dim"),
            ("│                       ▼         │", "green"),
            ("│  [4-Orbital Matsubara FLEX]     │", "text"),
            ("│   Wick-verified · JSON archive  │", "muted"),
            ("└─────────────────────────────────┘", "line"),
        ],
    },
]


def wrap_text(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font, features=NO_LIGA) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_subnet_tile(draw, x, y, w, h, top_text, sub_text):
    draw.rectangle([x, y, x + w, y + h], fill=(*TILE, 255), outline=(*LINE, 255), width=1)
    m, bl = 8, 11
    bc = (*LINE, 155)
    draw.line([(x + m, y + m), (x + w - m, y + m)], fill=bc, width=1)
    draw.line([(x + m, y + m), (x + m, y + m + bl)], fill=bc, width=1)
    draw.line([(x + w - m, y + m), (x + w - m, y + m + bl)], fill=bc, width=1)
    draw.line([(x + m, y + h - m), (x + w - m, y + h - m)], fill=bc, width=1)
    draw.line([(x + m, y + h - m - bl), (x + m, y + h - m)], fill=bc, width=1)
    draw.line([(x + w - m, y + h - m - bl), (x + w - m, y + h - m)], fill=bc, width=1)

    f_top = ImageFont.truetype(F_BOLD, 17)
    f_sub = ImageFont.truetype(F_REG, 16)
    tx, ty = x + 18, y + 20
    draw.text((tx, ty), top_text, font=f_top, fill=(*GREEN, 255), features=NO_LIGA)
    tw = draw.textlength(top_text, font=f_top, features=NO_LIGA)
    r = 4
    lx, ly = int(tx + tw + 11), int(ty + 10)
    draw.ellipse([lx - r, ly - r, lx + r, ly + r], fill=(*LED, 255))
    draw.text((tx, ty + 31), sub_text, font=f_sub, fill=(*MUTED, 255), features=NO_LIGA)


def render_card(spec, logo_img, out_path):
    W, H = 1280, 640
    canvas = Image.new("RGBA", (W, H), (*BG, 255))
    draw = ImageDraw.Draw(canvas)

    cx0, cy0, cx1, cy1 = 18, 18, W - 18, H - 18
    draw.rectangle([cx0, cy0, cx1, cy1], fill=(*CARD, 255), outline=(*LINE, 255), width=1)

    # Top header bar with real sub [topology-icon] net wordmark
    hx, hy = cx0 + 44, cy0 + 25
    canvas.alpha_composite(logo_img, (hx, hy))

    f_cat = ImageFont.truetype(F_MED, 18)
    sep_x = hx + logo_img.width + 20
    draw.text((sep_x, hy + 8), "/", font=f_cat, fill=(*DIM, 255), features=NO_LIGA)
    draw.text((sep_x + 22, hy + 8), spec["cat"], font=f_cat, fill=(*GREEN, 255), features=NO_LIGA)
    cat_w = draw.textlength(spec["cat"], font=f_cat, features=NO_LIGA)
    lx, ly = int(sep_x + 22 + cat_w + 13), int(hy + 18)
    draw.ellipse([lx - 4, ly - 4, lx + 4, ly + 4], fill=(*LED, 255))

    right_lbl = "MITNC-1.1  ·  SUB-NET.AT"
    rw = draw.textlength(right_lbl, font=f_cat, features=NO_LIGA)
    draw.text((cx1 - 44 - rw, hy + 8), right_lbl, font=f_cat, fill=(*MUTED, 255), features=NO_LIGA)

    div_y = cy0 + 84
    draw.line([(cx0 + 44, div_y), (cx1 - 44, div_y)], fill=(*LINE, 120), width=1)

    top_y = div_y + 42
    bot_y = cy1 - 44

    # Left column
    lx0, left_w = cx0 + 44, 610
    repo = spec["repo"]
    tsize = 54
    while tsize > 32:
        f_title = ImageFont.truetype(F_BOLD, tsize)
        if draw.textlength(repo, font=f_title, features=NO_LIGA) <= left_w:
            break
        tsize -= 2
    draw.text((lx0, top_y + 6), repo, font=f_title, fill=(*TEXT, 255), features=NO_LIGA)

    f_desc = ImageFont.truetype(F_REG, 22)
    dy = top_y + 100
    for ln in wrap_text(draw, spec["desc"], f_desc, left_w):
        draw.text((lx0, dy), ln, font=f_desc, fill=(*MUTED, 255), features=NO_LIGA)
        dy += 34

    tile_w, tile_h, tile_gap = 192, 92, 17
    ty = bot_y - tile_h
    for idx, (t_top, t_sub) in enumerate(spec["tiles"]):
        draw_subnet_tile(draw, lx0 + idx * (tile_w + tile_gap), ty, tile_w, tile_h, t_top, t_sub)

    # Right column: Unicode box-drawing schematic terminal panel
    rx0, ry0, rx1, ry1 = cx0 + 690, top_y, cx1 - 44, bot_y
    draw.rectangle([rx0, ry0, rx1, ry1], fill=(*TILE, 255), outline=(*LINE, 255), width=1)
    f_asc = ImageFont.truetype(F_REG, 19)
    n_lines = len(spec["art"])
    line_h = 28
    start_y = ry0 + (ry1 - ry0 - n_lines * line_h) // 2
    block_w = draw.textlength("┌" + "─" * 33 + "┐", font=f_asc, features=NO_LIGA)
    asc_x = int(rx0 + (rx1 - rx0 - block_w) / 2)
    for i, (line_txt, cname) in enumerate(spec["art"]):
        draw.text((asc_x, start_y + i * line_h), line_txt, font=f_asc, fill=(*COLOR_MAP[cname], 255), features=NO_LIGA)

    canvas.convert("RGB").save(out_path, format="PNG", optimize=True)


def main():
    ap = argparse.ArgumentParser(description="Generate Sub-Net GitHub Social Preview PNGs (1280x640).")
    ap.add_argument("--out-dir", default=DEFAULT_OUT)
    ap.add_argument("--logo", default=DEFAULT_LOGO)
    ap.add_argument("--contact-sheets", action="store_true")
    ap.add_argument("repos", nargs="*", help="Optional subset of repo names to generate.")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    for spec in CARDS:
        for ln, _ in spec["art"]:
            assert len(ln) == 35, f"{spec['repo']} bad width {len(ln)}: {ln!r}"

    logo_src = Image.open(args.logo).convert("RGBA")
    bbox = logo_src.getbbox()
    if bbox:
        logo_src = logo_src.crop(bbox)
    logo_h = 34
    logo_w = int(round(logo_src.width * (logo_h / logo_src.height)))
    logo_img = logo_src.resize((logo_w, logo_h), Image.Resampling.LANCZOS)

    selected = [s for s in CARDS if not args.repos or s["repo"] in args.repos]
    paths = []
    for spec in selected:
        out_path = os.path.join(args.out_dir, f"{spec['repo']}.png")
        render_card(spec, logo_img, out_path)
        paths.append(out_path)
        print(f"{spec['repo']:24s} -> {os.path.getsize(out_path)/1024:.1f} KiB")

    if args.contact_sheets and paths:
        for sidx, start in enumerate(range(0, len(paths), 9), 1):
            chunk = paths[start:start + 9]
            cols, rows, tw, th = 3, 3, 640, 320
            sheet = Image.new("RGB", (cols * tw + 40, rows * th + 40), (0, 0, 0))
            for i, p in enumerate(chunk):
                im = Image.open(p).resize((tw, th), Image.Resampling.LANCZOS)
                r, c = divmod(i, cols)
                sheet.paste(im, (10 + c * (tw + 10), 10 + r * (th + 10)))
            sp = os.path.join(args.out_dir, f"_contact_sheet_{sidx}.png")
            sheet.save(sp, format="PNG", optimize=True)
            print(f"Contact sheet {sidx}: {sp}")


if __name__ == "__main__":
    main()
