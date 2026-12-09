"""wasteland_corrugated_footlocker — 920x480x420 mm military barracks corrugated-steel footlocker.

Ribbed painted_metal (#546046) trunk with steel (#383c40) padlock hasp and a hinged lid on
s3d.joint('locker_lid_hinge', axis='X', range=(0, 95)).
"""
import sand3d as s3d

METAL = ("painted_metal", "#546046")
STEEL = ("steel", "#383C40")

W, D, H = 920, 480, 420
BODY_H = 300


def build():
    parts = []
    body = s3d.box("locker_body", W, D, BODY_H)
    body = s3d.cut(body, s3d.at(s3d.box("locker_cavity", W - 48, D - 48, BODY_H - 40), z=40))
    parts.append(s3d.material(body, *METAL))

    # corrugated side ribs
    for i in range(6):
        x = -340 + i * 136
        for sy in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rib_{i}_{'f' if sy < 0 else 'b'}", 40, 16, 220),
                       x=x, y=sy * (D / 2 + 8), z=50), *METAL))

    # lid: slab + raised corrugated ribs, hinged along the back top edge
    lid = s3d.at(s3d.box("locker_lid", W, D, 40), z=BODY_H)
    lid = s3d.join(lid,
                    s3d.at(s3d.box("lid_rib_0", 40, D - 60, 24), x=-340, z=BODY_H + 40),
                    s3d.at(s3d.box("lid_rib_1", 40, D - 60, 24), x=-136, z=BODY_H + 40),
                    s3d.at(s3d.box("lid_rib_2", 40, D - 60, 24), x=136, z=BODY_H + 40),
                    s3d.at(s3d.box("lid_rib_3", 40, D - 60, 24), x=340, z=BODY_H + 40))
    lid = s3d.material(lid, *METAL)
    s3d.joint("locker_lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    parts.append(lid)

    # padlock hasp on the front face
    hasp = s3d.at(s3d.box("padlock_hasp", 90, 20, 120), y=-(D / 2 + 10), z=BODY_H - 60)
    hasp = s3d.join(hasp, s3d.at(s3d.box("padlock_body", 60, 26, 70), y=-(D / 2 + 13), z=BODY_H - 110))
    parts.append(s3d.material(hasp, *STEEL))
    return s3d.assembly("wasteland_corrugated_footlocker", *parts)
