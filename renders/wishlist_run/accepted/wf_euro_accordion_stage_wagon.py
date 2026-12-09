"""Folk-band accordion parade float with giant pleated bellows."""
import sand3d as s3d

WAGON_RED = ("painted_metal", "#C92020")
BELLOWS_CREAM = ("fabric", "#F2EBE0")
BELLOWS_DARK = ("painted_metal", "#22252A")
WHEEL_DARK = ("painted_metal", "#2A2D32")
TRIM_GOLD = ("brass", "#D8A84E")

W, D, H = 2600, 1250, 1950


def build():
    parts = []
    # Stage wagon chassis (2600 x 1250 x 420 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("wagon_chassis", 2600, 1250, 420), *WAGON_RED), z=0)
    parts.append(chassis)

    # 4 chunky dark wheels (d=480, z=0..480)
    with s3d.facets(12):
        for wx in (-980, 980):
            for wy in (-600, 600):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 480, 80), *WHEEL_DARK),
                    x=wx,
                    y=wy - 40 if wy > 0 else wy + 40,
                    z=240,
                    rx=90,
                )
                parts.append(wheel)

    # Giant pleated cream accordion bellows centerpiece (z=420..1520)
    for i in range(6):
        bz = 420 + i * 180
        bmat = BELLOWS_CREAM if i % 2 == 0 else BELLOWS_DARK
        bellows = s3d.at(
            s3d.material(s3d.box(f"accordion_bellows_{i}", 1100, 720, 180), *bmat),
            z=bz,
        )
        parts.append(bellows)

    # Left & right keyboard end-casings (z=420..1520)
    for side, cx in [("left", -720), ("right", 720)]:
        casing = s3d.at(
            s3d.material(s3d.box(f"accordion_casing_{side}", 340, 760, 1100), *WAGON_RED),
            x=cx,
            z=420,
        )
        parts.append(casing)

    # Top & bottom brass trim rails (z=1520..1560)
    for rz in (420, 1520):
        rail = s3d.at(
            s3d.material(s3d.box(f"brass_rail_{rz}", 1780, 780, 40), *TRIM_GOLD),
            z=rz,
        )
        parts.append(rail)

    # Crown finial reaching exact z=1950
    finial = s3d.at(
        s3d.material(s3d.box("crown_finial", 220, 220, 390), *TRIM_GOLD),
        z=1560,
    )
    parts.append(finial)

    return s3d.assembly("wf_euro_accordion_stage_wagon", *parts)
