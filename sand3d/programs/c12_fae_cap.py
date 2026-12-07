"""Fae mushroom-house cap: red drum + six-facet frustum dome + 13 ceramic dots.

Rim hexagon 6000.000 mm across corners (side 3000, overhanging the crown's
interior hexagon exactly), drum band 0..900, dome lofting to a 1400 mm top
hexagon at 2450 — the gently flattened peak. Dots: one per dome facet, six on
the drum band, one on top; each a single hexagonal prism of ceramic white.
"""
import math

import sand3d as s3d

RIM_D, TOP_D = 6000, 1400
DRUM_H, DOME_TOP = 900, 2450
DOT_D, DOT_T = 560, 70
RED = ("painted_metal", "#C8323C")
WHITE = ("ceramic", "#F2EFE4")

# dome facet: bottom apothem 2598.076 at z=900 -> top apothem 606.218 at z=2450
_RUN = (RIM_D - TOP_D) * math.sqrt(3) / 4          # 1991.858 inward over the rise
_RISE = DOME_TOP - DRUM_H
_TILT = math.degrees(math.atan(_RUN / _RISE))      # 52.093 deg from vertical
_LEAN = 90 - _TILT                                 # prism ry lean that matches the facet


def dot():
    d = s3d.extrude("dot", s3d.polygon(6, DOT_D), DOT_T)
    s3d.material(d, *WHITE)
    return d


def build():
    drum = s3d.extrude("drum", s3d.polygon(6, RIM_D), DRUM_H)
    s3d.material(drum, *RED)
    dome = s3d.loft("dome",
                    s3d.at(s3d.polygon(6, RIM_D), z=DRUM_H),
                    s3d.at(s3d.polygon(6, TOP_D), z=DOME_TOP))
    s3d.material(dome, *RED)
    body = s3d.join(drum, dome)

    parts = [body]
    # six dome-facet dots, centred at z=1675, sunk 45 into the facet
    n_r, n_z = math.cos(math.radians(_TILT)), math.sin(math.radians(_TILT))
    for k in range(6):
        psi = math.radians(30 + 60 * k)
        r_mid = RIM_D * math.sqrt(3) / 4 - _RUN * 0.5   # facet apothem at mid-rise
        px = r_mid * math.cos(psi) - 45 * n_r * math.cos(psi)
        py = r_mid * math.sin(psi) - 45 * n_r * math.sin(psi)
        pz = (DRUM_H + DOME_TOP) / 2 - 45 * n_z
        parts.append(s3d.at(dot(), ry=_LEAN, rz=30 + 60 * k, x=px, y=py, z=pz))
    # six drum-band dots, sunk 25 into the band faces
    for k in range(6):
        psi = math.radians(30 + 60 * k)
        r0 = RIM_D * math.sqrt(3) / 4 - 25
        parts.append(s3d.at(dot(), ry=90, rz=30 + 60 * k,
                            x=r0 * math.cos(psi), y=r0 * math.sin(psi), z=415))
    # one dot flat on the flattened peak
    parts.append(s3d.at(dot(), z=DOME_TOP - 20))
    return s3d.assembly("c12_fae_cap", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_fae_cap.glb")
