# Bi(111) bilayer: OpenMX and FPLO fixtures

Two DFT calculations of the same free-standing Bi(111) bilayer (buckled honeycomb, 2 Bi), with
SOC, in OpenMX and in FPLO. Used by `TestModels.bi111_openmx()`, `TestModels.bi111_fplo()`
(test/setup.jl of del2341/hop-mn, files registered in its `test/Data.toml`) and the FPLO
real-space tests (hop-mn spec `docs/specs/2026-12-10-fplo-realspace.md` §3). Made 2026-12-10.
The input generators and the FPLO launch script are in `scripts/` (`gen_omx.py`,
`make_fplo_in.py`, `set_bandplot.py`, `run_fplo_node.sh`).

## Structure (one OpenMX relaxation, PBE, no SOC; used unchanged in both codes)

- Hexagonal cell, Å: a1 = (a, 0, 0), a2 = (−a/2, a√3/2, 0), a3 = (0, 0, c) (OpenMX input).
  FPLO builds its own vectors from the same a, c and angles (P-3m1, 164):
  a1 = a(√3/2, −1/2, 0), a2 = a(0, 1, 0), a3 = (0, 0, c) — the same lattice rotated by −30°.
- **a = 4.448 Å**, **h = 1.7681 Å** (buckling, z2 − z1), c = 25.0 Å (vacuum 23.23 Å).
- τ (fractional, both codes): Bi1 (1/3, 2/3, 0.464638), Bi2 (2/3, 1/3, 0.535362).
  Cartesian in the OpenMX frame (Å): Bi1 (0, 2.568054, 11.61595), Bi2 (2.224, 1.284027, 13.38405).
  Bi–Bi bond 3.1179 Å.
- How a and h were found (OpenMX 3.9, `Bi8.0-s2p2d1` + `Bi_PBE19`, PBE, no SOC, k 15×15×1, 300 Ry,
  scf.criterion 1e-9):
  - E(a) scan; at each a the buckling relaxed with `MD.Type Opt` (x, y fixed by `MD.Fixed.XYZ`,
    z free), `MD.Opt.criterion 5e-5` Ha/Bohr:

    | a (Å) | E − E_min (meV/cell) | h (Å) |
    |---|---|---|
    | 4.200 | 105.525 | 1.87547 |
    | 4.250 | 67.315 | 1.85347 |
    | 4.300 | 36.771 | 1.83120 |
    | 4.350 | 15.833 | 1.81014 |
    | 4.400 | 3.698 | 1.78778 |
    | 4.425 | 0.826 | 1.77787 |
    | 4.450 | 0.000 | 1.76743 |
    | 4.475 | 1.123 | 1.75710 |
    | 4.500 | 4.048 | 1.74664 |
    | 4.550 | 16.939 | 1.72532 |
    | 4.600 | 35.327 | 1.70554 |

  - Cubic fit on 4.40–4.50 Å (residual 0.004 meV): a_min = 4.4478 Å (other fits: 4.4466–4.4489 Å);
    rounded to **4.448 Å**.
  - Final relaxation at a = 4.448 Å with `MD.Opt.criterion 1e-5`: z = 0.46463785, 0.53536215
    → h = 1.768107 Å, written as **1.7681 Å** (positions symmetrized about z = 1/2).

## openmx/ (OpenMX 3.9 on ning, `~/software/openmx3.9/openmx3.9/work/openmx`, md5 1c8a798e…)

- `bi111.dat`: input. PBE (`GGA-PBE`), `Bi8.0-s2p2d1` + `Bi_PBE19` (5d 6s 6p, 15 e/atom),
  `scf.SpinPolarization NC`, `scf.SpinOrbit.Coupling on`, k 15×15×1, 300 Ry, 300 K,
  scf.criterion 1e-10, `HS.fileout on`, `Band.dispersion on` on Γ–M–K–Γ
  (OpenMX reduced k: Γ (0,0,0), M (1/2,0,0), K (1/3,1/3,0); 40 + 23 + 46 points).
  `DATA.PATH` is ning's: change it to rerun elsewhere.
- `bi111.scfout`: binary `.scfout` **with `bi111.out` appended** (`cat bi111.out >> bi111.scfout`),
  as `load_openmx` needs.
- `bi111.Band`: OpenMX band file (Hartree; header μ).
- Result: converged in 23 SCF iterations (NormRD 8e-12), 52 s wall on 16 MPI ranks;
  Utot = −151.875627864640 Ha; spin moment 0.
  **μ (E_F) = −0.135660969089 Ha = −3.6915228 eV.** 52 orbitals (26/atom with spin), 30 electrons.
- Gap on the path: VBM −0.21923 eV (on Γ–M at k = (0.0513, 0, 0) reduced), CBM +0.18455 eV at Γ,
  **gap 0.4038 eV**, relative to μ.

```bash
# ning
python3 gen_omx.py soc 4.448 1.7681 bi111 > bi111.dat
source /opt/intel/oneapi/setvars.sh; export OMP_NUM_THREADS=1
mpirun -np 16 ~/software/openmx3.9/openmx3.9/work/openmx bi111.dat -nt 1 > bi111.std
cat bi111.out >> bi111.scfout
```

## fplo/ (FPLO 22.00-62, `fplo22-dist-r2` on mp node49, `DIST=0`)

- `=.in`: SCF input made with pyfplo `fedit` (22.00-62) on ning: P-3m1 (164), lengths in Å,
  latcon (4.448, 4.448, 25.0), angles (90, 90, 120), Wyckoff Bi (1/3, 2/3, 0.464638);
  full-relativistic, PBE (`Perdew Burke Ernzerhof 96`), non-magnetic, k 15×15×1 (tetrahedron),
  default basis, 100 iterations to 1e-6 (density). Valence basis per Bi: 5s 5p 5d 6s 6p 7s 7p 6d
  (44 states, 23 e); 88 valence and 120 core states in the cell, 46 valence electrons.
- `+band`: band run from the converged density: the same `=.in` with the band plot switched on
  (`fed.bandplot(active=True, points=[Γ (0,0,0), M (1/√3,0,0), K (1/√3,1/3,0), Γ])`, FPLO units
  2π/a Cartesian, 50 divisions, 119 k). Energies are E − E_F in eV; header E_F −3.9274457 eV.
- `raw_header.txt`, `raw.bin`: `FPLO_EXPORT_RAW` export (patched FPLO, `DIST=0`) from the same
  converged `=.dens`. Load with `FPLOModel(dir)`.
- Result: SCF converged in 13 iterations (last deviation 0.66e-6), 12 s wall on 16 ranks × 2
  threads (27 irreducible k); EE = −43163.215340361901 Ha.
  **E_F = −0.144331 Ha = −3.9274457 eV** (tetrahedron).
- Gap on the path: VBM +0.00531 eV (on Γ–M at k = (0.0671, 0, 0) 2π/a), CBM +0.46469 eV at Γ,
  **gap 0.4594 eV**, relative to E_F. FPLO's tetrahedron E_F lies 5 meV below the VBM on the path
  (the VBM is between mesh points); use the occupation (46 valence states) or the mid-gap, not
  E_F, to separate occupied and empty bands.
- Check: `FPLOModel` eigenvalues at Γ, M, K agree with `+band` to 3.1e-7 eV within ±2 eV of E_F.

```bash
# ning: =.in (pyfplo from ~/bin/22.00-62/1/2/FPLO/FPLO22.00-62/PYTHON, fedit on PATH)
python3.10 make_fplo_in.py 4.448 1.7681 25.0          # SCF =.in
python3.10 set_bandplot.py                            # in a copy: band-plot =.in
# mp node49 (held SLURM allocation; no new job): bundled Intel MPI 2021.7.1, fork bootstrap
export I_MPI_HYDRA_BOOTSTRAP=fork I_MPI_FABRICS=shm OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 FPLO_DIAG_THREADS=2
unset FPLO_DIST_KS
mpirun -n 16 -ppn 16 ~/fplo_eval/dist/bin/fplo22-dist-r2 > out             # scf/
mpirun -n 16 -ppn 16 ~/fplo_eval/dist/bin/fplo22-dist-r2 > out             # band/ (band =.in + =.dens)
mkdir raw; FPLO_EXPORT_RAW=$PWD/raw mpirun -n 16 -ppn 16 ~/fplo_eval/dist/bin/fplo22-dist-r2 > out  # export/
```

## k path

Γ–M–K–Γ in both codes. The lattices differ by a rotation, so the same points have different
reduced coordinates only through the lattice vectors: M and K are (1/2, 0, 0) and (1/3, 1/3, 0) in
the reduced coordinates of each code's own reciprocal vectors.
