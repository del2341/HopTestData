#!/usr/bin/env python3
"""Bi(111) bilayer FPLO =.in in the current directory:
   PYTHONPATH=<pyfplo> PATH=<fedit dir>:$PATH /usr/bin/python3.10 make_fplo_in.py <a Ang> <h Ang> [c Ang]
P-3m1 (164), Bi at 2d (1/3,2/3,1/2-h/2c) -> (2/3,1/3,1/2+h/2c): same fractional positions as the OpenMX input.
Full-relativistic, PBE (vxc 5), k 15x15x1, default basis, 100 iterations to 1e-6 (density)."""
import sys
import pyfplo.fedit as fedit
a, h = float(sys.argv[1]), float(sys.argv[2])
c = float(sys.argv[3]) if len(sys.argv) > 3 else 25.0
z = 0.5 - h / (2 * c)
fed = fedit.Fedit()
fed.resetPipeInput(recreate=True)
fed.symmetry(compound="Bi(111) bilayer", spacegroup=164, type='cry', units='ang',
             latcon=[a, a, c], angles=['90.', '90.', '120.'],
             atoms=[['Bi', [1.0 / 3, 2.0 / 3, z]]])
fed.relativistic('full')
fed.vxc(version='5')
fed.bzintegration([15, 15, 1])
fed.iteration(n=100, acc=1e-6)
fed.pipeFedit()
