"""Triple-butterfly chrome blower scoop with three red throttle discs."""
import sand3d as s3d

CHROME = ("chrome", "#cfd6dc")
RED = ("painted_metal", "#c82824")

W, D, H = 380, 520, 240


def build():
    parts = []
    # Tapered chrome intake hood (hollowed mouth) at z=0..240
    outer = s3d.at(s3d.material(s3d.box("hood_outer", W, D, H), *CHROME), z=0)
    inner = s3d.at(s3d.box("hood_inner", W - 24, D - 24, H - 24), z=12)
    mouth = s3d.at(s3d.box("hood_mouth", W - 48, 60, H - 48), y=-D // 2 + 20, z=24)
    hood = s3d.cut(outer, inner, mouth)
    parts.append(hood)

    # Three red throttle butterfly discs inside the mouth
    with s3d.facets(12):
        for i, x in enumerate((-100, 0, 100)):
            disc = s3d.at(s3d.material(s3d.cylinder(f"butterfly_disc_{i}", 96, 10), *RED),
                          x=x, y=-180, z=120, rx=90)
            parts.append(disc)

    # Articulated butterfly mechanism on the centre disc
    s3d.joint("butterfly_open", parts[3], on=s3d.bbox(hood, "-Y"),
               kind="revolute", axis="X", range=(0, 90))
    return s3d.assembly("mod_blower_bugcatcher_scoop", *parts)
