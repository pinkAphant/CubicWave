"""Standard sleeping pillow lying flat with a crowned body and pinched welt."""
import sand3d as s3d

WIDTH = 660
DEPTH = 480
HEIGHT = 140
FABRIC = ("fabric", "#F3F0EA")


def _section(h, x):
    profile = s3d.rect(h, 432, chamfer=10)
    return s3d.at(profile, x=x, z=h / 2, ry=90)


def build():
    with s3d.facets(10):
        body = s3d.loft(
            "crowned_pillow_body",
            _section(22, -330),
            _section(100, -260),
            _section(136, 0),
            _section(100, 260),
            _section(22, 330),
        )
    body = s3d.material(body, *FABRIC)
    welt = s3d.chamfer(s3d.box("pinched_perimeter_welt", 660, 480, 22), 8)
    welt = s3d.material(welt, *FABRIC)
    welt = s3d.at(welt, z=59)
    return s3d.assembly("pillow_standard_flat", body, welt)
