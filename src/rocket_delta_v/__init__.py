from __future__ import annotations

import math
def solve(isp_s, mass_initial_kg, mass_final_kg, g0=9.80665):
    if min(isp_s,mass_initial_kg,mass_final_kg,g0)<=0 or mass_final_kg>mass_initial_kg: raise ValueError("require positive values and final mass <= initial")
    return isp_s*g0*math.log(mass_initial_kg/mass_final_kg)
