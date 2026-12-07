"""smash_crate_pine_slatted — 800x800x800 mm diagonal-braced pine cargo shipping crate.

Inner pine plank box core (730^3 at z=35) wrapped on all six faces by flush pine frame
battens (70x35) with one 45 deg oak diagonal brace plank per side face, stepped 12 mm off
the batten faces so no trim planes are coplanar. Dynamic physics prop (16 kg).
"""
import sand3d as s3d

W, H = 800, 800
CORE = 730
BAT_W, BAT_T = 70, 35

PINE = ("pine", "#c9a06a")
OAK = ("oak", "#8a6a42")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "crate_core",
    "mass_kg": {"crate_core": 16.0},
    "root_extras": {"propRole": "smash_crate_pine", "socketType": "prop", "contactDots": []},
}


def build():
    parts = [s3d.material(s3d.at(s3d.box("crate_core", CORE, CORE, CORE), z=35), *PINE)]

    # top and bottom face batten frames
    for zi, zc in (("bot", 0), ("top", H - BAT_T)):
        for i, yc in enumerate((-365, 365)):
            parts.append(s3d.material(s3d.at(s3d.box(f"bat_{zi}_long_{i}", W, BAT_W, BAT_T), y=yc, z=zc), *PINE))
        for i, xc in enumerate((-365, 365)):
            parts.append(s3d.material(s3d.at(s3d.box(f"bat_{zi}_short_{i}", BAT_W, 660, BAT_T), x=xc, z=zc), *OAK))

    # four side faces: bottom + top rails, two verticals, one 45 deg diagonal
    diag_pts = [(-328, 108), (-258, 108), (328, 692), (258, 692)]
    for fi, (face, sign) in enumerate((("y", -1), ("y", 1), ("x", -1), ("x", 1))):
        off = sign * 382.5
        if face == "y":
            parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_rail_bot", 730, BAT_T, BAT_W), y=off, z=35), *PINE))
            parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_rail_top", 730, BAT_T, BAT_W), y=off, z=695), *PINE))
            for i, xc in enumerate((-330, 330)):
                parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_vert_{i}", BAT_W, BAT_T, 590), x=xc, y=off, z=105), *PINE))
            diag = s3d.extrude(f"sf{fi}_diag", s3d.poly(diag_pts), BAT_T)
            diag = s3d.at(diag, rx=90, y=388 if sign > 0 else -353, z=0)
        else:
            parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_rail_bot", BAT_T, 730, BAT_W), x=off, z=35), *PINE))
            parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_rail_top", BAT_T, 730, BAT_W), x=off, z=695), *PINE))
            for i, yc in enumerate((-330, 330)):
                parts.append(s3d.material(s3d.at(s3d.box(f"sf{fi}_vert_{i}", BAT_T, BAT_W, 590), x=off, y=yc, z=105), *PINE))
            diag = s3d.extrude(f"sf{fi}_diag", s3d.poly(diag_pts), BAT_T)
            diag = s3d.at(diag, rx=90, rz=90, x=353 if sign > 0 else -388, y=0, z=0)
        parts.append(s3d.material(diag, *OAK))

    return s3d.assembly("smash_crate_pine_slatted", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_crate_pine_slatted.glb")
