"""Golden phoenix canopy parade float with swept brass tail-feather arches and glowing lotus lanterns."""
import sand3d as s3d

SCARLET = ("painted_metal", "#B81D24")
BRASS = ("brass", "#E2B43B")
GOLD = ("brass", "#F2C94C")
CRIMSON = ("painted_metal", "#8C161C")
LIGHT = ("light", "#FFAA3B")


def build():
    parts = []
    # Tiered scarlet platform seated at z=0
    base = s3d.at(s3d.material(s3d.box("float_base", 2600, 1150, 220), *SCARLET), z=0)
    tier2 = s3d.at(s3d.material(s3d.box("float_tier_2", 2200, 950, 180), *CRIMSON), z=220)
    parts.extend([base, tier2])

    # Central phoenix pedestal & glowing lotus lantern
    with s3d.facets(8):
        pedestal = s3d.at(s3d.material(s3d.cylinder("phoenix_pedestal", 420, 480), *BRASS), z=400)
        lantern_stem = s3d.at(s3d.material(s3d.cylinder("lantern_stem", 80, 320), *BRASS), z=880)
        lantern_core = s3d.at(s3d.material(s3d.sphere("lotus_lantern", 340), *LIGHT), z=1180)
        parts.extend([pedestal, lantern_stem, lantern_core])

    # Swept brass tail-feather arches (3 arches across Y)
    for idx, fy in enumerate((-360, 0, 360)):
        arch_l = s3d.at(s3d.material(s3d.box(f"tail_arch_l_{idx}", 90, 90, 1100), *BRASS), x=-920, y=fy, z=400, ry=-18)
        arch_r = s3d.at(s3d.material(s3d.box(f"tail_arch_r_{idx}", 90, 90, 1100), *BRASS), x=920, y=fy, z=400, ry=18)
        parts.extend([arch_l, arch_r])

    # Crown arch connecting the feather tips at z=2100
    crown_bar = s3d.at(s3d.material(s3d.box("crown_arch_bar", 1800, 860, 80), *GOLD), z=2020)
    parts.append(crown_bar)

    return s3d.assembly("wf_lny_phoenix_canopy_float", *parts)
