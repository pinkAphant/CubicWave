"""Angular V-shaped electric guitar on weighted floor cradle (440x300x1080 mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1E2024")
GUARD = ("plastic", "#F2F2EE")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#242830")
STEEL = ("steel", "#23262A")


def build():
    parts = []
    # Weighted floor cradle seated at z=0
    cradle_base = s3d.at(s3d.material(s3d.box("cradle_base", 220, 180, 24), *STEEL), y=60, z=0)
    cradle_stem = s3d.at(s3d.material(s3d.box("cradle_stem", 48, 48, 240), *STEEL), y=60, z=24)
    cradle_yoke = s3d.at(s3d.material(s3d.box("neck_yoke", 110, 60, 36), *RUBBER), y=60, z=264)
    parts.extend([cradle_base, cradle_stem, cradle_yoke])

    # Swept-wing V-shaped body (spans x=-220..+220, y=-150..+150)
    wing_l = s3d.at(s3d.material(s3d.box("wing_l", 220, 260, 28), *BODY), x=-110, y=-20, z=280, ry=-18)
    wing_r = s3d.at(s3d.material(s3d.box("wing_r", 220, 260, 28), *BODY), x=110, y=-20, z=280, ry=18)
    center_hub = s3d.at(s3d.material(s3d.box("center_hub", 140, 220, 36), *BODY), y=-10, z=280)
    pickguard = s3d.at(s3d.material(s3d.box("v_pickguard", 120, 180, 12), *GUARD), y=-20, z=316)
    bridge = s3d.at(s3d.material(s3d.box("bridge", 90, 24, 16), *CHROME), y=-60, z=328)
    parts.extend([wing_l, wing_r, center_hub, pickguard, bridge])

    # Neck + pointed headstock reaching z=1080
    neck = s3d.at(s3d.material(s3d.box("neck", 48, 24, 580), *BODY), y=20, z=300)
    headstock = s3d.at(s3d.material(s3d.box("headstock", 90, 20, 200), *BODY), y=20, z=880)
    parts.extend([neck, headstock])

    return s3d.assembly("hobby_electric_guitar_flying_v", *parts)
