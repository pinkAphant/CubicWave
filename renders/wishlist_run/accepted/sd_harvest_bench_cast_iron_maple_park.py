"""sd_harvest_bench_cast_iron_maple_park — 1520x620x860 mm autumn cast-iron & oak park bench.

Scrolled `steel` (#262A2E) end frames, curved `oak` (#8A5C36) seat slats, and a
`brass` (#B88A38) maple-leaf filigree backrest panel.
"""
import sand3d as s3d

STEEL = ("steel", "#262A2E")
OAK = ("oak", "#8A5C36")
BRASS = ("brass", "#B88A38")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 42.0},
    "root_extras": {"propRole": "park_bench", "socketType": "seat", "contactDots": []},
}


def _end_frame(name, x):
    parts = []
    # front leg + rear leg (rear leg rises into the backrest)
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_leg_f", 44, 44, 420), *STEEL), x=x, y=-240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_leg_r", 44, 44, 860), *STEEL), x=x, y=240, z=0))
    # seat rail
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_rail", 44, 520, 40), *STEEL), x=x, z=380))
    # scrolled armrest: horizontal bar + curled scroll ring
    parts.append(s3d.at(s3d.material(s3d.box(f"{name}_arm", 40, 420, 30), *STEEL), x=x, y=-30, z=600))
    with s3d.facets(8):
        scroll = s3d.material(s3d.torus(f"{name}_scroll", 150, 26), *STEEL)
    parts.append(s3d.at(scroll, x=x, y=-240, z=520, rx=90))
    return s3d.group(f"{name}_group", *parts)


def build():
    parts = []
    parts.append(_end_frame("frame_l", -720))
    parts.append(_end_frame("frame_r", 720))

    # curved seat: three oak slats, outer pair tilted up slightly
    for i, (sy, tilt) in enumerate(((-150, 0), (0, 0), (150, 0))):
        slat = s3d.material(s3d.box(f"seat_slat_{i}", 1400, 130, 30), *OAK)
        parts.append(s3d.at(slat, y=sy, z=420, rx=tilt))

    # backrest: two oak rails + brass maple-leaf filigree panel
    parts.append(s3d.at(s3d.material(s3d.box("back_rail_lo", 1400, 30, 60), *OAK), y=250, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("back_rail_hi", 1400, 30, 60), *OAK), y=250, z=790))
    leaf = s3d.material(s3d.box("maple_leaf_panel", 420, 24, 200), *BRASS)
    parts.append(s3d.at(leaf, y=250, z=620))
    for i, lx in enumerate((-520, 0, 520)):
        parts.append(s3d.at(s3d.material(s3d.box(f"filigree_bar_{i}", 30, 24, 170), *BRASS), x=lx, y=250, z=620))

    return s3d.assembly("sd_harvest_bench_cast_iron_maple_park", *parts)
