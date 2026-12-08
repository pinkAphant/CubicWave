"""Hanging iron gibbet cage on oak stand with skull inside."""
import sand3d as s3d

OAK = ("oak", "#4E3422")
STEEL = ("steel", "#25282E")
BONE = ("ceramic", "#E4DDD0")


def build():
    parts = []
    # Heavy oak cross-base post seated at z=0
    base_x = s3d.at(s3d.material(s3d.box("base_cross_x", 780, 120, 90), *OAK), x=0, y=0, z=0)
    base_y = s3d.at(s3d.material(s3d.box("base_cross_y", 120, 780, 90), *OAK), x=0, y=0, z=0)
    post = s3d.at(s3d.material(s3d.box("gallows_post", 110, 110, 2060), *OAK), x=-280, y=0, z=90)
    arm = s3d.at(s3d.material(s3d.box("gallows_arm", 620, 90, 90), *OAK), x=0, y=0, z=2060)
    brace = s3d.at(s3d.material(s3d.box("gallows_brace", 260, 60, 60), *OAK), x=-160, y=0, z=1820, ry=-45)
    parts.extend([base_x, base_y, post, arm, brace])

    # Suspended cylindrical steel barred cage (z=420..1220)
    with s3d.facets(8):
        cage_bot = s3d.at(s3d.material(s3d.tube("cage_bottom_ring", 420, 360, 36), *STEEL), x=120, y=0, z=420)
        cage_top = s3d.at(s3d.material(s3d.tube("cage_top_ring", 420, 360, 36), *STEEL), x=120, y=0, z=1184)
        chain = s3d.at(s3d.material(s3d.cylinder("cage_hang_chain", 24, 840), *STEEL), x=120, y=0, z=1220)
        skull = s3d.at(s3d.material(s3d.sphere("cage_skull", 180), *BONE), x=120, y=0, z=456)
        parts.extend([cage_bot, cage_top, chain, skull])

    for i, (bx, by) in enumerate([(-180, 0), (180, 0), (0, -180), (0, 180), (-127, -127), (127, 127)]):
        bar = s3d.at(s3d.material(s3d.box(f"cage_bar_{i}", 24, 24, 764), *STEEL), x=120 + bx, y=by, z=438)
        parts.append(bar)

    return s3d.assembly("sd_skeleton_cage_hanging_gibbet_stand", *parts)
