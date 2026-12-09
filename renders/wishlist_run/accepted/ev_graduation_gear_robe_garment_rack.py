"""Wheeled steel commencement staging rack hung with 6 pleated academic gowns and colored hoods."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
ROBE = ("fabric", "#1C1E22")
HOOD_A = ("fabric", "#B82424")
HOOD_B = ("fabric", "#2458A8")
HOOD_C = ("fabric", "#E8E2D0")
HOOD_D = ("fabric", "#248848")
HOOD_E = ("fabric", "#E8A824")
HOOD_F = ("fabric", "#883898")
RUBBER = ("rubber", "#1E2024")

WIDTH = 1500
DEPTH = 580
HEIGHT = 1820


def build():
    parts = []
    # Wheeled steel rack base (z=0..120)
    base_bar = s3d.at(s3d.material(s3d.box("rack_base_bar", WIDTH, 80, 40), *STEEL), y=0, z=0)
    caster_l = s3d.at(s3d.material(s3d.box("caster_l", 60, 60, 80), *RUBBER), x=-680, y=0, z=0)
    caster_r = s3d.at(s3d.material(s3d.box("caster_r", 60, 60, 80), *RUBBER), x=680, y=0, z=0)
    parts.extend([base_bar, caster_l, caster_r])

    # Twin upright posts + top crossbar (z=80..1820)
    post_l = s3d.at(s3d.material(s3d.box("upright_post_l", 44, 44, 1740), *STEEL), x=-728, y=0, z=80)
    post_r = s3d.at(s3d.material(s3d.box("upright_post_r", 44, 44, 1740), *STEEL), x=728, y=0, z=80)
    crossbar = s3d.at(s3d.material(s3d.box("top_crossbar", WIDTH, 44, 44), *STEEL), y=0, z=1776)
    parts.extend([post_l, post_r, crossbar])

    # 6 hanging academic gowns with colored hoods
    gown_xs = [-600, -360, -120, 120, 360, 600]
    hoods = [HOOD_A, HOOD_B, HOOD_C, HOOD_D, HOOD_E, HOOD_F]
    for idx, (gx, hmat) in enumerate(zip(gown_xs, hoods), start=1):
        hanger = s3d.at(s3d.material(s3d.box(f"gown_hanger_{idx}", 220, 24, 24), *STEEL), x=gx, y=0, z=1756)
        robe = s3d.at(s3d.material(s3d.box(f"academic_robe_{idx}", 210, 36, 1120), *ROBE), x=gx, y=0, z=620)
        hood = s3d.at(s3d.material(s3d.box(f"colored_hood_{idx}", 180, 44, 140), *hmat), x=gx, y=-4, z=1620)
        parts.extend([hanger, robe, hood])

    return s3d.assembly("ev_graduation_gear_robe_garment_rack", *parts)
