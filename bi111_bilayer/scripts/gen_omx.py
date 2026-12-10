#!/usr/bin/env python3
"""Bi(111) bilayer OpenMX input: gen_omx.py <mode relax|soc> <a Ang> <h Ang> <name> [c Ang]
Hexagonal cell a1=(a,0,0), a2=(-a/2, a*sqrt3/2, 0), a3=(0,0,c); Bi at (1/3,2/3,1/2-h/2c), (2/3,1/3,1/2+h/2c)."""
import sys, math
mode, a, h, name = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
c = float(sys.argv[5]) if len(sys.argv) > 5 else 25.0
s3 = math.sqrt(3.0)
z1, z2 = 0.5 - h / (2 * c), 0.5 + h / (2 * c)
common = f"""System.CurrrentDirectory    ./
System.Name                 {name}
level.of.stdout             1
level.of.fileout            1
DATA.PATH                   /home/ning/software/openmx3.9/openmx3.9/DFT_DATA19

Species.Number              1
<Definition.of.Atomic.Species
 Bi   Bi8.0-s2p2d1   Bi_PBE19
Definition.of.Atomic.Species>

Atoms.Number                2
Atoms.SpeciesAndCoordinates.Unit   FRAC
<Atoms.SpeciesAndCoordinates
 1  Bi  0.333333333333333  0.666666666666667  {z1:.15f}   7.5 7.5{'  0.0 0.0  0.0 0.0  0 off' if mode == 'soc' else ''}
 2  Bi  0.666666666666667  0.333333333333333  {z2:.15f}   7.5 7.5{'  0.0 0.0  0.0 0.0  0 off' if mode == 'soc' else ''}
Atoms.SpeciesAndCoordinates>
Atoms.UnitVectors.Unit      Ang
<Atoms.UnitVectors
 {a:.10f}  0.0000000000  0.0000000000
 {-a/2:.10f}  {a*s3/2:.10f}  0.0000000000
 0.0000000000  0.0000000000  {c:.10f}
Atoms.UnitVectors>

scf.XcType                  GGA-PBE
scf.ElectronicTemperature   300.0
scf.energycutoff            300.0
scf.maxIter                 400
scf.EigenvalueSolver        band
scf.Kgrid                   15 15 1
scf.Mixing.Type             rmm-diisk
scf.Init.Mixing.Weight      0.05
scf.Min.Mixing.Weight       0.001
scf.Max.Mixing.Weight       0.30
scf.Mixing.History          30
scf.Mixing.StartPulay       10
"""
if mode == "relax":
    tail = """scf.SpinPolarization        off
scf.SpinOrbit.Coupling      off
scf.criterion               1.0e-9

MD.Type                     Opt
MD.maxIter                  100
MD.Opt.criterion            5.0e-5
<MD.Fixed.XYZ
 1  1 1 0
 2  1 1 0
MD.Fixed.XYZ>
"""
else:
    tail = """scf.SpinPolarization        NC
scf.SpinOrbit.Coupling      on
scf.criterion               1.0e-10

MD.Type                     Nomd
HS.fileout                  on

Band.dispersion             on
Band.Nkpath                 3
<Band.kpath
 40   0.0 0.0 0.0         0.5 0.0 0.0           G M
 23   0.5 0.0 0.0         0.333333333333333 0.333333333333333 0.0   M K
 46   0.333333333333333 0.333333333333333 0.0   0.0 0.0 0.0     K G
Band.kpath>
"""
print(common + "\n" + tail, end="")
