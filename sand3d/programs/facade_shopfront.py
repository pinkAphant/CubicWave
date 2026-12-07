"""GTA III shopfront: roll-down shutter, stepped awning, sign band, cap.

Portland-grade gray. Opening 2400 x 1600 at sill 300 behind 16 shutter ribs;
the awning is three corbelled steps (lattice-pure, no rotated boxes); the
sign is extruded text facing -Y, plastic gold on a dark panel.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 200
OW, OZ0, OZ1 = 2400, 300, 1900  # opening w, base, top
GRAY = ("concrete", "#8e8b83")
SHUT_A = ("steel", "#6b6f72")
SHUT_B = ("steel", "#7c7f7a")
AWNING = ("plastic", "#3f5747")
SIGN_BG = ("plastic", "#1e2226")
SIGN_FG = ("plastic", "#e8c14d")
GRAY_D = ("concrete", "#6f6c64")


def build(w=W, h=H, t=T):
    side = (w - OW) / 2
    pier_l = s3d.material(s3d.at(s3d.box("pier_l", side, t, h),
                                 x=-(w / 2 - side / 2)), *GRAY)
    pier_r = s3d.material(s3d.at(s3d.box("pier_r", side, t, h),
                                 x=+(w / 2 - side / 2)), *GRAY)
    apron = s3d.material(s3d.at(s3d.box("apron", OW, t, OZ0)), *GRAY)
    over = s3d.material(s3d.at(s3d.box("over", OW, t, h - OZ1), z=OZ1), *GRAY)
    cap = s3d.material(s3d.at(s3d.box("cap", w, 220, 100), y=-10, z=h - 100),
                       *GRAY_D)
    ribs_a = ribs_b = None
    for i in range(16):
        r = s3d.material(s3d.at(s3d.box(f"rib{i}", OW, 40, 100),
                                 y=-80, z=OZ0 + i * 100),
                         *(SHUT_A if i % 2 == 0 else SHUT_B))
        if i % 2 == 0:
            ribs_a = r if ribs_a is None else s3d.join(ribs_a, r)
        else:
            ribs_b = r if ribs_b is None else s3d.join(ribs_b, r)
    shutter = s3d.group("shutter", ribs_a, ribs_b)
    steps = ((300, 1800), (200, 1900), (100, 2000))  # reach out, rise
    awning = None
    for reach, z0 in steps:
        s = s3d.material(s3d.at(s3d.box("step", 2500, reach, 100),
                                y=-100 - reach / 2, z=z0), *AWNING)
        awning = s if awning is None else s3d.join(awning, s)
    panel = s3d.material(s3d.at(s3d.box("sign_panel", OW, 20, 520),
                                y=-110, z=2300), *SIGN_BG)
    letters = s3d.extrude("sign", s3d.text("NOODLE", 420), 40)
    letters = s3d.at(letters, rx=90)
    letters = s3d.material(s3d.at(letters, x=0, y=-160, z=2340,
                                  anchor="-Y-Z"), *SIGN_FG)
    return s3d.assembly("facade_shopfront", pier_l, pier_r, apron, over, cap,
                        shutter, awning, panel, letters)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/facade_shopfront_3x3.glb")
