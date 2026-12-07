"""mon_art_ibeam_starburst — 3800x3800x4100 mm industrial steel I-beam starburst sculpture.

Six bright-orange painted I-beams welded at 35-65 deg angles through a central bolted
steel gusset core at z=1600, bursting out of a 2800 mm octagonal concrete plinth.
Three lower beams anchor squarely into the pad.
"""
import math

import sand3d as s3d

ORANGE = ("painted_metal", "#d8531a")
CONCRETE = ("concrete", "#8a8a84")
STEEL = ("steel", "#4c525a")

FLANGE_W = 260
BEAM_H = 300


def _ibeam(name, length):
    """I-section profile extruded `length` along +Z, origin at the base-end centre."""
    w, h, tf, tw = FLANGE_W, BEAM_H, 44, 36
    pts = [
        (-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, -h / 2 + tf), (tw / 2, -h / 2 + tf),
        (tw / 2, h / 2 - tf), (w / 2, h / 2 - tf), (w / 2, h / 2), (-w / 2, h / 2),
        (-w / 2, h / 2 - tf), (-tw / 2, h / 2 - tf), (-tw / 2, -h / 2 + tf), (-w / 2, -h / 2 + tf),
    ]
    return s3d.extrude(name, s3d.poly(pts), length)


def _beam(name, length, x, y, z, ry, rz):
    return s3d.at(_ibeam(name, length), x=x, y=y, z=z, ry=ry, rz=rz)


def build():
    with s3d.facets(8):
        plinth = s3d.material(
            s3d.at(s3d.cylinder("octagon_plinth", 2800, 360), z=0), *CONCRETE)

    # central bolted gusset core at z=1600
    core = s3d.material(s3d.at(s3d.box("gusset_core", 520, 520, 520), z=1340), *STEEL)
    bolts = []
    with s3d.facets(8):
        for bx in (-180, 180):
            for by in (-180, 180):
                b = s3d.at(s3d.cylinder(f"gusset_bolt_{bx}_{by}", 60, 40), x=bx, y=by, z=1840)
                bolts.append(s3d.material(b, *STEEL))

    beams = [
        # three lower anchor beams: feet embedded in the plinth, rising through the core
        _beam("beam_anchor_x", 4497, -1091, 0, 300, 40, 0),      # tip sets +X = 1900
        _beam("beam_anchor_y", 4497, 0, -1091, 300, 40, 90),     # tip sets +Y = 1900
        _beam("beam_anchor_diag", 2200, 500, 500, 300, 20, 225),  # short diagonal anchor
        # three upper burst beams through the core
        _beam("beam_burst_x", 2175, -105, 12, 1450, 52, 180),    # tip sets -X = -1900
        _beam("beam_burst_y", 2175, 12, -105, 1450, 52, 270),    # tip sets -Y = -1900
        _beam("beam_burst_up", 2595, 74, 46, 1560, 15, 45),      # near-vertical, sets z=4100
    ]
    beams = [s3d.material(b, *ORANGE) for b in beams]

    return s3d.assembly("mon_art_ibeam_starburst", plinth, core, *bolts, *beams)
