"""560x520x620 mm stylized low-poly event generator (spider box distro) seated at z=0.

Yellow `painted_metal` (#e8b820) roll-cage temporary power distribution box with 6 covered
`plastic` (#1e2024) twist-lock outlets and breakers. Author in mm with `s3d.facets(12)`
(<= 540 tris) and distinct named sand3d materials.
"""
import sand3d as s3d

YELLOW = ("painted_metal", "#e8b820")
DARK = ("plastic", "#1e2024")
STEEL = ("steel", "#3a3f45")

W, D, H = 560, 520, 620


def build():
    s3d.facets(12)
    parts = []
    # roll-cage skids + corner posts
    for sx in (-1, 1):
        skid = s3d.at(s3d.box("roll_skid", 40, D, 40), x=sx * (W / 2 - 20), z=0)
        parts.append(s3d.material(skid, *STEEL))
        for sy in (-1, 1):
            post = s3d.at(s3d.box("cage_post", 40, 40, H - 40),
                          x=sx * (W / 2 - 20), y=sy * (D / 2 - 20), z=40)
            parts.append(s3d.material(post, *YELLOW))
    # main distribution box body
    body = s3d.at(s3d.box("distro_body", W - 80, D - 80, 420), z=40)
    parts.append(s3d.material(body, *YELLOW))
    # top roll-cage bar
    bar = s3d.at(s3d.box("handle_top_bar", W - 80, 40, 40), z=H - 40)
    parts.append(s3d.material(bar, *STEEL))
    for sx in (-1, 1):
        hp = s3d.at(s3d.box("handle_post", 40, 40, 120), x=sx * (W / 2 - 60), z=460)
        parts.append(s3d.material(hp, *STEEL))
    # 6 covered twist-lock outlets on the front face
    for i in range(6):
        ox = -180 + (i % 3) * 180
        oz = 120 + (i // 3) * 180
        outlet = s3d.at(s3d.box("twistlock_outlet", 110, 20, 110), x=ox, y=-(D / 2 - 40), z=oz)
        parts.append(s3d.material(outlet, *DARK))
    return s3d.assembly("ev_event_generator_spider_box_distro", *parts)
