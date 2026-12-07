"""blind_shutter_louver_1200 — interior plantation louvered window shutters, twin hinged panels.

1220x75x1440mm, window back at +Y, room face at -Y. Mitered white-painted birch perimeter
casement frame (birch #EFECE6, 42mm border); left and right framed shutter doors (each
565x36x1356mm) fitted with 16 tilted horizontal louvered birch slats (10mm thick, pitched
20 deg) and vertical center tilt-bar strips, swinging cleanly inward into the room via
s3d.joint('shutter_l', sh_l, kind='revolute', axis='-Z', range=(0, 120)) and
s3d.joint('shutter_r', sh_r, kind='revolute', axis='Z', range=(0, 120)).
"""
import sand3d as s3d

W, T, H = 1220, 75, 1440
BORDER = 42
BIRCH = ("birch", "#EFECE6")

PIECE_META = {
    "mass_kg": {"shutter_l": 12.0, "shutter_r": 12.0},
}

DOOR_W, DOOR_H, DOOR_T = 565, 1356, 36
STILE = 52
DOOR_Z0 = BORDER  # doors sit inside the casement border


def shutter_door(name, cx):
    z0 = DOOR_Z0
    parts = [
        s3d.material(s3d.at(s3d.box(name + "_stile_l", STILE, DOOR_T, DOOR_H),
                     x=cx - DOOR_W / 2 + STILE / 2, y=0, z=z0), *BIRCH),
        s3d.material(s3d.at(s3d.box(name + "_stile_r", STILE, DOOR_T, DOOR_H),
                     x=cx + DOOR_W / 2 - STILE / 2, y=0, z=z0), *BIRCH),
        s3d.material(s3d.at(s3d.box(name + "_rail_top", DOOR_W - 2 * STILE, DOOR_T, STILE),
                     x=cx, y=0, z=z0 + DOOR_H - STILE), *BIRCH),
        s3d.material(s3d.at(s3d.box(name + "_rail_bot", DOOR_W - 2 * STILE, DOOR_T, STILE),
                     x=cx, y=0, z=z0), *BIRCH),
    ]
    opening_h = DOOR_H - 2 * STILE
    pitch = opening_h / 16.0
    for i in range(16):
        zc = z0 + STILE + pitch * (i + 0.5)
        parts.append(s3d.material(
            s3d.at(s3d.box(name + "_louver", DOOR_W - 2 * STILE, 34, 10),
                   x=cx, y=-4, z=zc - 5, rx=20),
            *BIRCH,
        ))
    parts.append(s3d.material(
        s3d.at(s3d.box(name + "_tiltbar", 22, 14, opening_h - 30),
               x=cx, y=-26, z=z0 + STILE + 15), *BIRCH))
    return s3d.group(name, *parts)


def build():
    case_l = s3d.material(
        s3d.at(s3d.box("case_jamb_l", BORDER, T, H), x=-W / 2 + BORDER / 2, y=0, z=0),
        *BIRCH,
    )
    case_r = s3d.material(
        s3d.at(s3d.box("case_jamb_r", BORDER, T, H), x=+W / 2 - BORDER / 2, y=0, z=0),
        *BIRCH,
    )
    case_top = s3d.material(
        s3d.at(s3d.box("case_head", W - 2 * BORDER, T, BORDER), x=0, y=0, z=H - BORDER),
        *BIRCH,
    )
    case_sill = s3d.material(
        s3d.at(s3d.box("case_sill", W - 2 * BORDER, T, BORDER), x=0, y=0, z=0), *BIRCH
    )

    cx_l = -(DOOR_W / 2 + 3)
    cx_r = +(DOOR_W / 2 + 3)
    sh_l = shutter_door("shutter_l_door", cx_l)
    sh_r = shutter_door("shutter_r_door", cx_r)

    s3d.joint("shutter_l", sh_l, on=s3d.bbox(case_l, "+X-Z"),
              kind="revolute", axis="-Z", range=(0, 120))
    s3d.joint("shutter_r", sh_r, on=s3d.bbox(case_r, "-X-Z"),
              kind="revolute", axis="Z", range=(0, 120))

    return s3d.assembly(
        "blind_shutter_louver_1200", case_l, case_r, case_top, case_sill, sh_l, sh_r
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/blind_shutter_louver_1200.glb")
