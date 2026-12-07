"""camp_grill_park_pedestal — 560x520x960 mm municipal park pedestal charcoal grill.

Square steel post (90x90) in a concrete footing collar carrying a heavy 3-sided
open-front black steel firebox trough (z=680..960) with an ash/ember bed, plus
a hinged parallel-bar chrome cooking grate with twin spring handles
(joint grate_hinge, revolute axis -X, range 0..100 deg).
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
STEEL = ("steel", "#4A4F55")
BLACK = ("painted_metal", "#23262A")
CHROME = ("chrome", "#D9DEE3")
EMBER = ("light", "#FF7A2A")
ASH = ("soil", "#5A5048")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pedestal_post",
    "mass_kg": {"pedestal_post": 60.0},
    "root_extras": {"propRole": "park_grill", "socketType": "grill", "contactDots": []},
}


def build():
    parts = []

    # concrete footing collar and square steel post
    footing = s3d.chamfer(s3d.box("concrete_footing", 300, 300, 120), 16)
    parts.append(s3d.material(s3d.at(footing, z=0), *CONCRETE))
    post = s3d.box("pedestal_post", 90, 90, 680)
    parts.append(s3d.material(s3d.at(post, z=4), *STEEL))

    # 3-sided open-front firebox trough (front faces -Y)
    bottom = s3d.box("firebox_bottom", 472, 400, 20)
    parts.append(s3d.material(s3d.at(bottom, z=680), *BLACK))
    back = s3d.box("firebox_back", 484, 20, 268)
    parts.append(s3d.material(s3d.at(back, y=196, z=688), *BLACK))
    for side, xc in (("west", -250), ("east", 250)):
        wall = s3d.box(f"firebox_side_{side}", 20, 420, 276)
        parts.append(s3d.material(s3d.at(wall, x=xc, z=684), *BLACK))

    # ash and ember bed inside the trough
    ash = s3d.box("ash_bed", 470, 370, 30)
    parts.append(s3d.material(s3d.at(ash, y=5, z=698), *ASH))
    for i, cx in enumerate((-140, -40, 60, 160)):
        with s3d.facets(6):
            coal = s3d.sphere(f"ember_coal_{i}", 44)
        parts.append(s3d.material(s3d.at(coal, x=cx, y=-20 + (i % 2) * 60, z=722), *EMBER))

    # hinged parallel-bar cooking grate with twin spring handles
    frame_f = s3d.box("grate_frame_front", 500, 14, 14)
    frame_f = s3d.at(frame_f, y=-196, z=940)
    s3d.material(frame_f, *CHROME)
    frame_b = s3d.box("grate_frame_back", 500, 14, 14)
    frame_b = s3d.at(frame_b, y=186, z=940)
    s3d.material(frame_b, *CHROME)
    bars = [frame_f, frame_b]
    for k in range(7):
        bar = s3d.box(f"grate_bar_{k}", 10, 380, 10)
        bar = s3d.at(bar, x=-210 + k * 70, y=-7, z=942)
        s3d.material(bar, *CHROME)
        bars.append(bar)
    for tag, xc in (("west", -180), ("east", 180)):
        with s3d.facets(8):
            spring = s3d.cylinder(f"spring_handle_{tag}", 24, 150)
        spring = s3d.at(spring, rx=90, x=xc, y=-200, z=936)
        s3d.material(spring, *STEEL)
        bars.append(spring)
    grate_group = s3d.group("grate_group", *bars)

    s3d.joint("grate_hinge", grate_group, on=s3d.bbox(back, "+Y+Z"), axis="-X", range=(0, 100))

    return s3d.assembly("camp_grill_park_pedestal", *parts, grate_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_grill_park_pedestal.glb")
