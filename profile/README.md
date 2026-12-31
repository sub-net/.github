<p align="center">
  <a href="https://sub-net.at">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sub-net/.github/master/profile/logo-dark-800.png" />
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sub-net/.github/master/profile/logo-light-800.png" />
      <img alt="sub-net" src="https://raw.githubusercontent.com/sub-net/.github/master/profile/logo-light-800.png" width="320" />
    </picture>
  </a>
</p>

<p align="center">
  <strong>IT Infrastructure &middot; AI &amp; Local LLMs &middot; Open-Source Systems</strong><br />
  Bare-metal Ring-0 Rust unikernels, pure-Rust <code>#![no_std]</code> codecs &amp; robotics algorithms, and computational physics from <a href="https://sub-net.at">Sub-Net e.U.</a> (Hartl, Austria).
</p>


Every project below is an original implementation — zero hidden C codec wrappers, zero guest OS overhead where it counts, metric/SI units throughout, and MITNC-1.1-licensed unless noted otherwise.

---

## chaOS — Bare-Metal Ring-0 Rust Unikernel Stack

Run network services and GPU LLM inference directly in Ring 0 with no Linux guest OS, no kernel modules, and no Python at serving time.

| Project | What it does | Highlights |
|---|---|---|
| **[chaOS](https://github.com/sub-net/chaOS)** | Modular bare-metal Ring-0 `#![no_std]` Rust unikernel OS | Compile-time feature selection; PVH (~50 ms boot) & UEFI, IPv6, virtio, PCIe VFIO, ACPI NFIT NVDIMM, `ivshmem` |
| **[chaOS-sn-mc-blackwell](https://github.com/sub-net/chaOS-sn-mc-blackwell)** | Ring-0 LLM & vision inference engine for NVIDIA Blackwell (`GB202`) | RTX 5090 / RTX PRO 6000; up to **633 tok/s** verified (`Qwen4-35B-A3B`), PagedKV COW prefix caching, DFlash-2, Ring-0 ViT |
| **[chaOS-sn-mc-ampere](https://github.com/sub-net/chaOS-sn-mc-ampere)** | Ring-0 LLM inference module for NVIDIA Ampere (`GA102`) | RTX 3090 / RTX 3080; `Meta Muse-Glimmer-1.5-30B-NVFP4` + DFlash-2 (`block_size=16`) + Ring-0 ViT |
| **[chaOS-sn-mc-battlemage](https://github.com/sub-net/chaOS-sn-mc-battlemage)** | Ring-0 compute module for Intel Arc Pro B70 / Battlemage (`BMG-G31`) | **119.39 TFLOPS** FP16 XMX GEMM, `0 B` register spills, zero-scratch ZEBin v1.73 kernels on Proxmox VE |
| **[chaOS-anubis](https://github.com/sub-net/chaOS-anubis)** | Ring-0 `#![no_std]` PVH anti-bot PoW gate | HAProxy SPOE v2.0, Ed25519/HMAC, raw L2 (`0x88B5`) replay ring, `<10 ns` NVDIMM/`virtio-pmem` zero-restart hot policy reload |
| **[chaOS-kv](https://github.com/sub-net/chaOS-kv)** | Ring-0 IPv6 RESP2 (Redis-compatible) key-value store | In-memory and ACPI NFIT NVDIMM-persistent KV store built directly on `chaOS` |
| **[chaos-llm-bench](https://github.com/sub-net/chaos-llm-bench)** | OpenAI-compatible LLM benchmark & deterministic parity kit | Zero-dependency Python 3.11+ stdlib; cold-start, concurrency matrix, `tok/s/W` power telemetry, prefix-cache boundary parity |
| **[chaOS-ansible-snippets](https://github.com/sub-net/chaOS-ansible-snippets)** | Sanitized IPv6-first Ansible snippets for deploying `chaOS` | UEFI HTTP/PXE6 boot, Proxmox VFIO passthrough, ACPI NFIT NVDIMM, `ivshmem-plain`, PVH/UEFI VM playbooks |

---

## Sub-Algo — Pure-Rust `#![no_std]` Codecs & Robotics Algorithms

Original, MITNC-1.1-licensed `#![no_std]` + `alloc` Rust libraries shipping a consistent multi-target workspace: **Rust core**, **CLI**, panic-safe **C99 FFI** (`cdylib` + `staticlib` + `pkg-config`), **WebAssembly** (`wasm-bindgen`), and **WGSL GPU compute** (`wgpu`) where applicable.

Canonical Forgejo org: **[git.exil.es/algo](https://git.exil.es/algo)** (automatically push-mirrored here on every commit).

### Codecs & Compression

| Project | Wire Format | Domain & Highlights | Targets |
|---|---|---|---|
| **[SubWindSplat](https://github.com/sub-net/SubWindSplat)** | `WSP2`–`WSP6`, `WSA1` | Bit-exact lossless random-seek codec for animated Gaussian splats (**2×–10× faster** decode than C++17 upstream; **157–229 µs/frame** WGSL GPU) + **40.3×** training-free AtlasLC 3DGS compression | `no_std`, CLI, C99, WASM, WGSL, `.deb` |
| **[SubMeshPack](https://github.com/sub-net/SubMeshPack)** | `SMP4` | GLB & full glTF 2.0 scene codec — 12–16-bit quantization (crack-free global grid), `oct8`/`oct10` normals, meshlet triangle-strip coding, decoder-adaptive Recoil rANS | `no_std`, CLI, C99, WASM |
| **[SubGridPack](https://github.com/sub-net/SubGridPack)** | `SGP1` v4/v5 | Error-bounded 2D/3D scientific raster & volumetric brick codec — 3-level STZ hierarchical cubic-spline prediction, exact NoData bitmask, I/P frames, progressive tiled & ROI decode | `no_std`, CLI, C99, WASM, `.deb` |
| **[SubDepthPack](https://github.com/sub-net/SubDepthPack)** | `SDP1`, `ALRI` v1 | Lossless & bounded-quantization SIMD codec for 16-bit RGB-D depth, radiometric thermal, and LiDAR range frames (`MED_2D`/`HORIZ_DELTA`, `SIMD_PFOR`, Recoil rANS & `ALRI` v1 front-end) | `no_std`, CLI, C99, WASM, `.deb` |
| **[SubSeriesPack](https://github.com/sub-net/SubSeriesPack)** | `SSP1`, `ALRT` v1 | Bit-exact IEEE-754 streaming decimal-XOR (`DeXOR`), seekable blocks, and alert-preserving bounded compression for float telemetry & time-series | `no_std`, CLI, C99, WASM, `.deb` |
| **[SubVoxelPack](https://github.com/sub-net/SubVoxelPack)** | `SVP1` | Multi-material SVDAG/brick voxel codec, Antipodal GWN solid voxelizer, and Surface Nets / greedy mesher | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubPointPack](https://github.com/sub-net/SubPointPack)** | `SPT1` | Progressive Morton-octree-indexed multi-attribute 3D LiDAR point cloud codec with bit-plane slicing and Recoil rANS | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubAnimPack](https://github.com/sub-net/SubAnimPack)** | `SAP1` | Error-bounded skeletal animation and joint-trajectory codec with log-map/smallest-3 quaternion coding and `O(1)` seek | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubTexPack](https://github.com/sub-net/SubTexPack)** | `STP1` | RDO GPU texture and PBR atlas supercompression codec with `BC7`/`BC4`/`BC5`/`ASTC 4×4` transcode and lossless MED planes | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubTensorPack](https://github.com/sub-net/SubTensorPack)** | `STN1` | GEMM-aligned lossless 4-way rANS, `EXP_MANT_SPLIT`, MX-native VQ, and FWHT KV-cache tensor codec | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |

### Robotics, Vision, Geometry & Layout

| Project | Wire Format | Domain & Highlights | Targets |
|---|---|---|---|
| **[SubVoxelCrown](https://github.com/sub-net/SubVoxelCrown)** | `SVC1` | Sparse `8×8×8` bitmask canopy voxelizer for porosity-aware Effective Volume, LAI, trunk caliper fitting, 3D DDA raycasting, Fast GICP & variable-rate `L/ha` spray maps | `no_std`, SIMD, CLI, C99, WASM, WGSL |
| **[SubRowAlign](https://github.com/sub-net/SubRowAlign)** | — | Gap-tolerant orchard & row-crop trunk registration (RANSAC + DTW + cascade-graph matching) in local metric ENU for RTK-degraded field robotics | `no_std`, CLI, C99, WASM |
| **[SubPathPlan](https://github.com/sub-net/SubPathPlan)** | — | Slope-energy and battery-aware coverage & headland-turn route planner over row graphs and DEMs (terramechanics model, cross-slope hazard checks, CARP sortie splitting) | `no_std`, CLI, C99, WASM |
| **[SubTagPose](https://github.com/sub-net/SubTagPose)** | `TGP1` | Fiducial `tag36h11` detector, `PnP-ProCay78` planar pose solver, and Huber multi-tag `SE(3)`/`SE(2)` alignment | `no_std`, SIMD, CLI, C99, WASM, `.deb` |
| **[SubTrackMOT](https://github.com/sub-net/SubTrackMOT)** | `STM1` | Rectangular Jonker-Volgenant assignment, `ByteTrack`, and `OC-SORT` multi-object tracker with 2D/3D cost kernels | `no_std`, SIMD, CLI, C99, WASM, `.deb` |
| **[SubOrthoRoute](https://github.com/sub-net/SubOrthoRoute)** | `SOR1` | Port-constrained orthogonal graph layout and multi-layer H/V channel router with certified geometric checks | `no_std`, CLI, C99, WASM, `.deb` |

### Physics, Networking & Signal Processing

| Project | Wire Format | Domain & Highlights | Targets |
|---|---|---|---|
| **[SubHydroFlow](https://github.com/sub-net/SubHydroFlow)** | `SHF1` | DEM hydrology, tiled Priority-Flood, MUSCL-Hancock shallow-water solver, Eikonal, and horizon/SVF physics | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubWireFEC](https://github.com/sub-net/SubWireFEC)** | `SWF1` | Streaming Tetrys/SW-RLNC and block Cauchy MDS Reed-Solomon / RaptorQ-style packet erasure FEC over `GF(2⁸)` | `no_std`, SIMD, CLI, C99, WASM, `.deb` |
| **[SubRoomDSP](https://github.com/sub-net/SubRoomDSP)** | `SRD1` | Zero-alloc coupled GFDN reverberator and HOA1–HOA3 / MagLS spatial audio DSP | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |
| **[SubBioDSP](https://github.com/sub-net/SubBioDSP)** | `SBD1` | Causal Riemannian SPD EEG/SSVEP and WiFi-CSI signal processing library with SOS filtering and MUSIC | `no_std`, SIMD, CLI, C99, WASM, WGSL, `.deb` |

---

## Embedded Systems & Hardware

| Project | What it does | Highlights |
|---|---|---|
| **[argus-rl](https://github.com/sub-net/argus-rl)** | Cleanroom Rust IP camera daemon & Novatek HDAL/board crates (`ARMv7` / `NT98566` / Reolink RLC-820A `IPC_56064M8MP`) | **`~2.5–3.1 MiB` RSS**; pure-Rust `std` + `libc` only; dual-stream 4K H.265+AAC & H.264 RTSP-over-TCP, native 4K HW JPEG, IR/motion, unbrickable streaming `mtd9` OTA ([canonical](https://git.exil.es/Sub-Net-Public/argus-rl)) |

---

## AI Benchmarks & Evaluation

| Project | What it does |
|---|---|
| **[llm-benchmark](https://github.com/sub-net/llm-benchmark)** | Reproducible head-to-head shootouts between self-hosted open-weight models — LLMs, VLMs, and classifiers ([canonical](https://git.exil.es/Sub-Net-Public/llm-benchmark)) |
| **[reasoning-language](https://github.com/sub-net/reasoning-language)** | Does the language of thought matter? Reasoning-language benchmarks on self-hosted Qwen3.8-Flash-Next across natural languages, dense-symbolic notation, and 32 reasoning media ([canonical](https://git.exil.es/Sub-Net-Public/reasoning-language)) |

---

## Computational Physics & Research

| Project | What it does |
|---|---|
| **[superconductor](https://github.com/sub-net/superconductor)** | First-principles PBE+U (Quantum ESPRESSO 7.2) and Wick-verified multiorbital Matsubara FLEX code, relaxed crystal structures, and raw JSON provenance datasets for bilayer nickelate oxyfluorides (La<sub>1+y</sub>Ba<sub>2−y</sub>Ni<sub>2</sub>O<sub>5</sub>F<sub>2</sub>, Zenodo `10.5281/zenodo.25251193`) |

---

**Website:** [sub-net.at](https://sub-net.at) · **Algorithm Forge:** [git.exil.es/algo](https://git.exil.es/algo) · **Contact:** `florian.berthold@sub-net.at`
