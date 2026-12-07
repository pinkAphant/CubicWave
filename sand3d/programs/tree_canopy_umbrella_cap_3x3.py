"""tree_canopy_umbrella_cap_3x3 — Treehouse Roof Umbrella Canopy Cap (3000 x 3000 x 1800 mm).

Snaps on top of a 3.0 x 3.0 m treehouse or trunk pillar. 2-tier faceted 12-gon
parasol leaf dome (3000 x 3000 mm footprint at z = 0..1800), hollowed underneath
via s3d.cut with radiating timber branch ribs (#5c4028) visible from below and
lush faceted forest green (#2d6a4f / #40916c) above.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 1800
BARK = ("pine", "#5c4028")
FOREST_MID = ("pine", "#2d6a4f")
FOREST_TOP = ("pine", "#40916c")

PIECE_META = {
    "colliderMode": "convexHull",
}


def build():
    # Lower parasol tier (z = 0..1080, exact 3000 x 3000 footprint via 12-gon d=3000)
    tier_lower = s3d.loft(
        "canopy_lower",
        s3d.at(s3d.polygon(12, 3000), z=0),
        s3d.at(s3d.polygon(12, 1320), z=1080),
    )
    void_lower = s3d.loft(
        "void_lower",
        s3d.at(s3d.polygon(12, 2600), z=-40),
        s3d.at(s3d.polygon(12, 1100), z=760),
    )
    tier_lower = s3d.material(s3d.cut(tier_lower, void_lower), *FOREST_MID)

    # Upper sunlit crown tier (z = 920..1800)
    tier_upper = s3d.loft(
        "canopy_upper",
        s3d.at(s3d.polygon(12, 1800), z=920),
        s3d.at(s3d.polygon(12, 140), z=1800),
    )
    void_upper = s3d.loft(
        "void_upper",
        s3d.at(s3d.polygon(12, 1460), z=880),
        s3d.at(s3d.polygon(12, 260), z=1460),
    )
    tier_upper = s3d.material(s3d.cut(tier_upper, void_upper), *FOREST_TOP)

    # Radiating timber branch ribs visible from underneath inside the hollow dome
    hub = s3d.at(s3d.extrude("branch_ribs", s3d.polygon(12, 540), 740), z=80)
    for angle in (0, 60, 120):
        rib = s3d.loft(
            "rib",
            s3d.at(s3d.rect(2440, 130), z=120),
            s3d.at(s3d.rect(1160, 110), z=680),
        )
        hub = s3d.join(hub, s3d.at(rib, rz=angle))
    s3d.material(hub, *BARK)

    return s3d.assembly("tree_canopy_umbrella_cap_3x3", tier_lower, tier_upper, hub)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tree_canopy_umbrella_cap_3x3.glb")
