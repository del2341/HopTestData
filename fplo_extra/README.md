# fplo_extra/: FPLO raw exports with labels, σ and positions, and FPLO's own KREF matrices

For HopMN (`del2341/hop-mn`, spec `docs/specs/2026-12-11-fplo-export-extra.md`, registry
`test/Data.toml`). Written by fplo-develop (dell1, 2026-12-11) with the patched FPLO 22 3j
binary `fplo22-dist-3j-x` (md5 895a9ccbe59c96f7effa5e89b12fcee8; patch
`del2341/FPLO-mpi-modified` 4f62647, `modified/patches/export-extra/`), switches
`FPLO_EXPORT_RAW=… FPLO_EXPORT_RAW_EXTRA=labels,sigma,position FPLO_EXPORT_RAW_KREF=kref_k.txt`,
4 MPI ranks (dell1 `~/fplo_export_x_tests/<case>/exp_x4/`).

| case | system | nvdim / nchidim |
|---|---|---|
| `bi_fr` | Bi(111) bilayer (the `=.in` of `bi111_bilayer/fplo/`, re-converged on dell1), full-relativistic | 88 / 120 |
| `bi_sr` | same, scalar-relativistic | 44 / 60 |
| `mos2_fr` | MoS2 AA bilayer (6 atoms, 13×13×1, `fplo_kit100` eqx 0150_m039_MoS2_AA), full-relativistic | 212 / 64 |
| `mos2_sr` | same, scalar-relativistic | 106 / 32 |

- `mos2_fr/raw.bin` (173 MB) is above GitHub's file limit: it is the release asset
  `fplo_extra_mos2_fr_raw.bin` of release `fplo-extra-2026-12-11` of this repository.
- `kref.bin` is cut to its first 3 k points (Γ, q0 = (0.137, 0.071, 0.023), q1 = (−0.21, 0.33, 0),
  Cartesian Bohr⁻¹): `head -c $((size/9*3))` of the 9-point file, `nk 3` in `kref_header.txt`.
- A KREF file is only valid with the `raw.bin` next to it: the core eigenvectors (cv arrays)
  change between runs by a unitary rotation inside degenerate core multiplets.
