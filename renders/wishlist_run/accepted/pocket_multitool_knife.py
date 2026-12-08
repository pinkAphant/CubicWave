"""Classic red Swiss-style pocket multi-tool knife lying flat with half-open blade."""
import sand3d as s3d

RED = ("glossy_plastic", "#C82228")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("brushed_steel", "#C8D0D8")


def build():
    # Lower red scale (z=0..10)
    lower_scale = s3d.at(
        s3d.material(s3d.box("lower_scale", 92, 22, 10), *RED),
        z=0,
    )

    # Upper red scale (z=12..22)
    upper_scale = s3d.at(
        s3d.material(s3d.box("upper_scale", 92, 22, 10), *RED),
        z=12,
    )

    # Chrome crest emblem on top
    crest = s3d.at(
        s3d.material(s3d.box("chrome_crest", 24, 14, 2), *CHROME),
        x=-18,
        z=20,
    )

    # Half-open main blade extending from front (+X)
    blade = s3d.at(
        s3d.material(s3d.box("main_blade", 34, 10, 4), *STEEL),
        x=60,
        z=10,
    )

    # Half-open corkscrew wire extending from rear (-X)
    with s3d.facets(8):
        corkscrew = s3d.at(
            s3d.material(s3d.cylinder("corkscrew_wire", 4, 28), *STEEL),
            x=-44,
            z=11,
            ry=90,
        )

    return s3d.assembly(
        "pocket_multitool_knife",
        lower_scale,
        upper_scale,
        crest,
        blade,
        corkscrew,
    )
