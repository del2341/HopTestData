#!/usr/bin/env python3
"""Switch on FPLO's band plot (Gamma-M-K-Gamma) in an existing =.in (current dir).
Points in FPLO's units (Cartesian, 2pi/a). FPLO lattice for P-3m1: a1 = a(sqrt3/2,-1/2,0), a2 = a(0,1,0),
so M = (1/sqrt3, 0, 0) and K = (1/sqrt3, 1/3, 0) (FPLO's own special_sympoints)."""
import math
import pyfplo.fedit as fedit
m = 1.0 / math.sqrt(3.0)
fed = fedit.Fedit(recreate=False)
fed.bandplot(active=True, weights=False, ksteps=None,
             points=[['$~G', [0, 0, 0]], ['M', [m, 0, 0]], ['K', [m, 1.0 / 3.0, 0]], ['$~G', [0, 0, 0]]])
fed.pipeFedit()
