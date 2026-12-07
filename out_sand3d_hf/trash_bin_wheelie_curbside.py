"""Suburban 240L dark-green rolling curbside wheelie bin (580x720x1080 mm).

Tapered ribbed hollow plastic body with open interior cavity, steel rear axle with
two 200 mm rubber wheels at z=0, molded rear push handle, and a contoured overhanging
flip-top lid on a rear hinge (joint lid_hinge, revolute axis -X, range 0..240 deg).
Smashable dynamic prop.
"""
import sand3d as s3d

PIECE_META = {
    "dynamic_root": True,
    "mass_kg": {"bin_body": 14.0},
}

GREEN = ("plastic", "#2E5E35")
DARK_GREEN = ("plastic", "#245029")
STEEL = ("steel", "#7A8086")
RUBBER = ("rubber", "#1C1E20")


def build():
    with s3d.facets(8):
        body = s3d.loft("bin_body",
                        s3d.at(s3d.rect(470, 600, r=40), z=90),
                        s3d.at(s3d.rect(540, 680, r=50), z=980))
        body = s3d.cut(body, s3d.loft("bin_cavity",
                                      s3d.at(s3d.rect(400, 530, r=30), z=160),
                                      s3d.at(s3d.rect(480, 620, r=40), z=990)))
    body = s3d.material(body, *GREEN)

    parts = [body]

    for i, xr in enumerate((-160, 0, 160)):
        rib_f = s3d.at(s3d.material(s3d.box("front_rib", 30, 26, 700), *DARK_GREEN),
                       x=xr, y=-318, z=160)
        rib_b = s3d.at(s3d.material(s3d.box("back_rib", 30, 26, 700), *DARK_GREEN),
                       x=xr, y=318, z=160)
        parts += [rib_f, rib_b]

    with s3d.facets(8):
        axle = s3d.at(s3d.material(s3d.cylinder("rear_axle", 30, 560), *STEEL),
                      x=-280, y=260, z=100, ry=90)
        wheel_l = s3d.at(s3d.material(s3d.cylinder("wheel_l", 200, 44), *RUBBER),
                         x=-284, y=260, z=100, ry=90)
        wheel_r = s3d.at(s3d.material(s3d.cylinder("wheel_r", 200, 44), *RUBBER),
                         x=240, y=260, z=100, ry=90)
    parts += [axle, wheel_l, wheel_r]

    handle = s3d.join(
        s3d.at(s3d.box("handle_post", 34, 30, 120), x=-180, z=880),
        s3d.at(s3d.box("handle_post", 34, 30, 120), x=180, z=880),
        s3d.at(s3d.box("handle_bar", 400, 40, 40), z=960),
    )
    handle = s3d.at(s3d.material(handle, *DARK_GREEN), y=320)
    parts.append(handle)

    lid = s3d.chamfer(s3d.box("flip_lid", 580, 720, 70), 16)
    lid = s3d.join(lid, s3d.at(s3d.box("lid_lip", 500, 640, 30), z=-30))
    lid = s3d.join(lid, s3d.at(s3d.cylinder("hinge_bar", 40, 420), x=-210, y=330, z=10, ry=90))
    lid = s3d.material(lid, *DARK_GREEN)
    lid = s3d.at(lid, z=1010)
    lid = s3d.joint("lid_hinge", lid,
                    on=s3d.bbox(body, "+Y+Z"),
                    kind="revolute", axis="-X", range=(0, 240))
    parts.append(lid)

    return s3d.assembly("trash_bin_wheelie_curbside", *parts)
