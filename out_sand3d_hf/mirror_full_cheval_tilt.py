"""mirror_full_cheval_tilt — 580x460x1620 mm cheval dressing mirror with real tilt pivot."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3A21")
GLASS = ("glass", "#D5E3EB")


def build():
    parts = []
    # twin walnut trestle feet, 460 deep, outer width 580
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"foot_{tag}", 56, 460, 40), x=sx * 262, z=0), *WALNUT))
    # low stretcher bar flush between the feet/standards
    parts.append(s3d.material(
        s3d.at(s3d.box("stretcher_bar", 468, 40, 50), z=120), *WALNUT))
    # vertical side standards rising to z=1040
    posts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        post = s3d.material(s3d.box(f"standard_{tag}", 56, 56, 1000), *WALNUT)
        post = s3d.at(post, x=sx * 262, z=40)
        parts.append(post)
        posts.append(post)
    # framed mirror assembly: stiles + rails spanning between, glass inset
    rails = []
    for sx, tag in ((-1, "l"), (1, "r")):
        rail = s3d.material(s3d.box(f"mirror_stile_{tag}", 44, 40, 1420), *WALNUT)
        rails.append(s3d.at(rail, x=sx * 218, z=200))
    top = s3d.material(s3d.at(s3d.box("mirror_top_rail", 392, 40, 44), z=1576), *WALNUT)
    bot = s3d.material(s3d.at(s3d.box("mirror_bottom_rail", 392, 40, 44), z=200), *WALNUT)
    glass = s3d.material(s3d.at(s3d.box("mirror_glass", 392, 12, 1332), y=-12, z=244), *GLASS)
    mirror = s3d.group("mirror_frame", *rails, top, bot, glass)
    s3d.joint("mirror_tilt", mirror, on=s3d.bbox(posts[0], "+X"),
              kind="revolute", axis="X", range=(-22, 22))
    parts.append(mirror)
    return s3d.assembly("mirror_full_cheval_tilt", *parts)
