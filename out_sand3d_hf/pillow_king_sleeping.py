"""pillow_king_sleeping — 900x500x150 mm king sleeping pillow lying flat, base z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#F4F1EC")


def _section(h, x):
    prof = s3d.rect(h, 500, r=min(h // 2 - 5, 75))
    return s3d.at(prof, x=x, ry=90)


def build():
    with s3d.facets(10):
        body = s3d.loft(
            "pillow_body",
            _section(80, -450),   # pinched end hem
            _section(140, -370),
            _section(150, -180),  # crowned center
            _section(150, 180),
            _section(140, 370),
            _section(80, 450),    # pinched end hem
        )
    body = s3d.material(body, *FABRIC)
    body = s3d.at(body, z=75)
    return s3d.assembly("pillow_king_sleeping", body)
