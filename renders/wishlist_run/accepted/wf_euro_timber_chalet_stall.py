"""European winter-market wooden chalet kiosk with hinged shutters and garland."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
PINE = ("pine", "#C89B66")
SLATE = ("painted_metal", "#2E3A46")
RED = ("painted_metal", "#B82A2A")
GOLD = ("brass", "#D4A446")
GREEN = ("leaf", "#2A6B3A")

W, D, H = 2400, 1500, 2650


def build():
    parts = []
    # Oak log-sided booth (2400 x 1200 x 2200)
    floor = s3d.at(s3d.material(s3d.box("chalet_floor", W, D, 80), *OAK), z=0)
    back = s3d.at(s3d.material(s3d.box("chalet_back", W, 120, 2120), *OAK), y=660, z=80)
    left = s3d.at(s3d.material(s3d.box("chalet_left", 120, 1200, 2120), *OAK), x=-1140, z=80)
    right = s3d.at(s3d.material(s3d.box("chalet_right", 120, 1200, 2120), *OAK), x=1140, z=80)
    counter = s3d.at(s3d.material(s3d.box("chalet_counter", W, 420, 60), *PINE), y=-540, z=920)
    parts.extend([floor, back, left, right, counter])

    # Shingled roof (z=2200..2650)
    roof = s3d.at(s3d.material(s3d.wedge("chalet_roof", W, D, 450, top=220), *SLATE), z=2200)
    parts.append(roof)

    # Hinged serving shutters on front posts
    for side, sx in [("left", -1140), ("right", 1140)]:
        post = s3d.at(s3d.material(s3d.box(f"front_post_{side}", 120, 120, 2120), *OAK), x=sx, y=-660, z=80)
        shutter = s3d.at(s3d.material(s3d.box(f"shutter_{side}", 1080, 40, 840), *PINE), x=sx * 0.5, y=-680, z=980)
        parts.extend([post, shutter])

    # Red & gold garland trim along front eaves
    with s3d.facets(6):
        for i in range(7):
            gx = -900 + i * 300
            bauble = s3d.at(s3d.material(s3d.sphere(f"garland_bauble_{i}", 60), *(RED if i % 2 == 0 else GOLD)), x=gx, y=-720, z=2140)
            parts.append(bauble)

    # Pine interior shelf
    shelf = s3d.at(s3d.material(s3d.box("interior_shelf", 2160, 300, 40), *PINE), y=360, z=1400)
    parts.append(shelf)

    awning_grp = s3d.group("awning_hinge_group", *[p for p in parts if p.name.startswith("shutter_")])
    s3d.joint("awning_hinge", awning_grp, on=s3d.bbox(counter, "-Y-Z"), kind="revolute", axis="X", range=(0, 90))

    return s3d.assembly("wf_euro_timber_chalet_stall", *parts, awning_grp)
