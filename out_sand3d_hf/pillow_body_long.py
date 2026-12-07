"""pillow_body_long — 1320x440x180 mm full-length hugging body pillow, flat at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#C9B2C2")


def _section(h, x):
    # after ry=90 the profile width maps vertical: pass (h, 440)
    prof = s3d.rect(h, 440, r=min(h // 2 - 5, 90))
    return s3d.at(prof, x=x, ry=90)


def build():
    with s3d.facets(10):
        body = s3d.loft(
            "pillow_body",
            _section(90, -660),   # pinched -X end
            _section(160, -560),
            _section(180, -350),  # full torso
            _section(180, 350),
            _section(160, 560),
            _section(90, 660),    # pinched +X end
        )
    body = s3d.material(body, *FABRIC)
    body = s3d.at(body, z=90)
    return s3d.assembly("pillow_body_long", body)
