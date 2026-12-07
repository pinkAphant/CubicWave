"""litter_pizza_box_stack — two stacked corrugated delivery pizza boxes, upper one with a real hinged lid (420x420x118 mm).

Lower closed `birch` (#C9A87A) corrugated box (376 mm square, rotated 7 deg so its diagonal
footprint matches the 420 mm stack envelope) under an upper hollow box tray (`s3d.shell`
12 mm walls) holding two chunky faceted cheese-and-pepperoni leftover wedges, closed by a
hinged red-and-cream lid via s3d.joint('top_lid_hinge', ..., axis='-X', range=(0, 105)).
Dynamic physics prop, 0.6 kg.
"""
import sand3d as s3d

W, D = 420, 420

BIRCH = ("birch", "#C9A87A")
RED = ("painted_metal", "#B3322B")
CREAM = ("painted_metal", "#EFE3C8")
CHEESE = ("foam", "#E8C554")
PEPPERONI = ("ceramic", "#8E2F26")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "pizza_box_lower",
    "mass_kg": {"pizza_box_lower": 0.6},
    "root_extras": {"propRole": "litter_pizza_box_stack", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def wedge(name, x, y, z, rz):
    pts = [(0, 0), (150, -46), (150, 46)]
    w = s3d.extrude(name, s3d.poly(pts), 14)
    return s3d.at(w, x=x, y=y, z=z, rz=rz)


def build():
    lower = s3d.material(
        s3d.at(s3d.box("pizza_box_lower", 376, 376, 56), z=0, rz=7), *BIRCH)

    tray = s3d.at(s3d.box("pizza_box_upper_tray", W, D, 42), z=56)
    tray = s3d.shell(tray, 12, open="+Z")
    tray = s3d.material(tray, *BIRCH)

    slice_a = s3d.material(wedge("pizza_wedge_a", -60, 10, 60, 30), *CHEESE)
    slice_b = s3d.material(wedge("pizza_wedge_b", 20, -40, 64, 170), *PEPPERONI)

    lid_panel = s3d.at(s3d.box("pizza_lid_panel", W, D, 12), z=98)
    lid_top = s3d.at(s3d.box("pizza_lid_top_inlay", 380, 380, 8), z=110)
    lid = s3d.group("pizza_box_lid",
                    s3d.material(lid_panel, *CREAM),
                    s3d.material(lid_top, *RED))
    s3d.joint("top_lid_hinge", lid, on=s3d.bbox(tray, "+Z-Y"),
              kind="revolute", axis="-X", range=(0, 105))

    return s3d.assembly("litter_pizza_box_stack", lower, tray, slice_a, slice_b, lid)
