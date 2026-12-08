"""Angular V-shaped electric guitar on weighted floor cradle (440x300x1080 mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1E2024")
GUARD = ("plastic", "#F2F2EE")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#242830")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Weighted floor cradle seated at z=0
    cradle_base = s3d.at(s3d.material(s3d.box("cradle_base", 260, 220, 24), *STEEL), z=0)
    cradle_yoke = s3d.at(s3d.material(s3d.box("cradle_yoke", 140, 60, 120), *RUBBER), y=40, z=24)
    parts.extend([cradle_base, cradle_yoke])

    # Swept-wing V-shaped body (z=120..560)
    v_body = s3d.at(s3d.material(s3d.box("v_body", 440, 28, 440), *BODY), y=-14, z=120)
    parts.append(v_body)

    # V-pickguard + chrome tune-o-matic bridge
    pickguard = s3d.at(s3d.material(s3d.box("v_pickguard", 220, 12, 260), *GUARD), y=-30, z=200)
    bridge = s3d.at(s3d.material(s3d.box("bridge", 90, 16, 44), *CHROME), y=-34, z=240)
    parts.extend([pickguard, bridge])

    # Neck + pointed headstock reaching z=1080
    neck = s3d.at(s3d.material(s3d.box("neck", 56, 22, 520), *BODY), y=-11, z=560)
    headstock = s3d.at(s3d.material(s3d.box("headstock", 110, 20, 140), *BODY), y=-10, z=940)
    parts.extend([neck, headstock])

    return s3d.assembly("hobby_electric_guitar_flying_v", *parts)
