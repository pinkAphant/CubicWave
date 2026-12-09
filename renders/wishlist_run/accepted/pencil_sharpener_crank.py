"""Clamp-style manual desktop pencil sharpener with rotating crank."""
import sand3d as s3d

BODY = ("painted_metal", "#4E6E58")
CHROME = ("chrome", "#D4DAE0")
OAK = ("oak", "#9A6E40")


def build():
    parts = []
    # Clamp base seated at z=0
    clamp_base = s3d.at(s3d.material(s3d.box("clamp_base", 72, 48, 16), *BODY), x=23, y=0, z=0)
    clamp_jaw = s3d.at(s3d.material(s3d.box("clamp_jaw", 64, 40, 24), *BODY), x=27, y=0, z=16)
    parts.extend([clamp_base, clamp_jaw])

    # Main sharpener body (72 x 72 x 72 at z=40)
    body = s3d.at(s3d.material(s3d.box("sharpener_body", 72, 72, 72), *BODY), x=-23, y=0, z=40)
    parts.append(body)

    # Chrome dial selector on front (-Y)
    with s3d.facets(12):
        dial = s3d.at(
            s3d.material(s3d.cylinder("chrome_dial", 28, 14), *CHROME),
            x=-23, y=-36, z=76, rx=90,
        )
        parts.append(dial)

    # Oak crank knob on +X side via revolute joint
    with s3d.facets(8):
        crank_arm = s3d.at(
            s3d.material(s3d.box("crank_arm", 10, 12, 12), *CHROME),
            x=18, y=0, z=76,
        )
        crank_knob = s3d.at(
            s3d.material(s3d.cylinder("oak_crank_knob", 22, 26), *OAK),
            x=22, y=0, z=76, ry=90,
        )
        crank_group = s3d.group("crank_group", crank_arm, crank_knob)
        parts.append(s3d.joint("sharpener_crank", crank_group, on=s3d.bbox(body, "+X"), kind="revolute", axis="X", range=(0, 360)))

    return s3d.assembly("pencil_sharpener_crank", *parts)
