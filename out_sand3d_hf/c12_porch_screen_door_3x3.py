"""C12 3000x160x2400 mm screened-in porch entry wall panel seated at z=0.

Flanking knee-wall/screen wings built as separate members around a clear
920x2080 mm walkthrough opening, and a real outward-swinging white `birch`
(#f3f0e8) framed screen door (lower kick panel, upper dark mesh `glass` #3b4248,
`chrome` latch) on a `screen_door_hinge` revolute joint, range (-105, 0).
"""
import sand3d as s3d

W, D, H = 3000, 160, 2400
OW, OH = 920, 2080               # clear walkthrough opening
WING_W = (W - OW) // 2           # 1040
KICK_H = 700
RAIL_T = 90
MESH_Z0, MESH_Z1 = 880, 2320

BIRCH = ("birch", "#f3f0e8")
MESH = ("glass", "#3b4248")
CHROME = ("chrome", "#c8ccd2")

PIECE_META = {"mass_kg": {"screen_door_hinge": 9.0}}


def wing(tag, xc):
    """One flanking wing: bottom plate, knee wall, mid rail, screen, top rail."""
    parts = [
        s3d.material(s3d.at(s3d.box(f"{tag}_bottom_plate", WING_W, D, RAIL_T), x=xc, z=0), *BIRCH),
        s3d.material(s3d.at(s3d.box(f"{tag}_knee_wall", WING_W, 40, KICK_H), x=xc, z=RAIL_T), *BIRCH),
        s3d.material(s3d.at(s3d.box(f"{tag}_knee_trim", WING_W - 40, 60, 30), x=xc, z=750), *BIRCH),
        s3d.material(s3d.at(s3d.box(f"{tag}_mid_rail", WING_W, D, RAIL_T), x=xc, z=RAIL_T + KICK_H), *BIRCH),
        s3d.material(s3d.at(s3d.box(f"{tag}_mesh_pane", WING_W - 80, 10, MESH_Z1 - MESH_Z0),
                            x=xc, z=MESH_Z0), *MESH),
        s3d.material(s3d.at(s3d.box(f"{tag}_top_rail", WING_W, D, H - MESH_Z1), x=xc, z=MESH_Z1), *BIRCH),
    ]
    # screen side stiles so the mesh reads as framed
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"{tag}_stile_{'l' if sx < 0 else 'r'}", 40, 60, MESH_Z1 - MESH_Z0),
                   x=xc + sx * (WING_W / 2 - 20), z=MESH_Z0), *BIRCH))
    return parts


def build():
    parts = []
    wx = OW / 2 + WING_W / 2
    wing_w = wing("wing_west", -wx)
    parts += wing_w
    parts += wing("wing_east", wx)
    hinge_jamb = wing_w[-1]   # east stile of the west wing, at the opening edge

    # header over the walkthrough opening + threshold
    parts.append(s3d.material(
        s3d.at(s3d.box("opening_header", OW, D, H - OH), x=0, z=OH), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("threshold", OW, D, 20), x=0, z=0), *BIRCH))

    # --- hinged screen door leaf (900 x 2040), hinge on the west jamb ---
    leaf = []
    stile_w = s3d.material(s3d.at(s3d.box("door_stile_hinge", 60, 40, 2040), x=-420, z=20), *BIRCH)
    stile_l = s3d.material(s3d.at(s3d.box("door_stile_latch", 60, 40, 2040), x=420, z=20), *BIRCH)
    leaf += [stile_w, stile_l]
    leaf.append(s3d.material(s3d.at(s3d.box("door_rail_bottom", 780, 40, 120), z=20), *BIRCH))
    leaf.append(s3d.material(s3d.at(s3d.box("door_rail_mid", 780, 40, 90), z=1000), *BIRCH))
    leaf.append(s3d.material(s3d.at(s3d.box("door_rail_top", 780, 40, 90), z=1970), *BIRCH))
    leaf.append(s3d.material(s3d.at(s3d.box("door_kick_panel", 780, 16, 860), z=140), *BIRCH))
    leaf.append(s3d.material(s3d.at(s3d.box("door_mesh_pane", 780, 8, 880), z=1090), *MESH))
    leaf.append(s3d.material(s3d.at(s3d.box("door_latch", 30, 30, 120), x=420, y=-35, z=1050), *CHROME))
    door = s3d.group("screen_leaf", *leaf)
    s3d.joint("screen_door_hinge", door, on=s3d.bbox(hinge_jamb, "+X+Y"),
              kind="revolute", axis="Z", range=(-105, 0))
    parts.append(door)

    return s3d.assembly("c12_porch_screen_door_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_screen_door_3x3.glb")
