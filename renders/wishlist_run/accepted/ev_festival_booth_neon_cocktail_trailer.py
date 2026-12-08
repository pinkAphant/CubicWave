"""Stylized low-poly festival neon cocktail trailer with serving hatch and palm sign."""
import sand3d as s3d

PINK = ("painted_metal", "#E878A8")
CYAN = ("light", "#40F0FF")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#22252A")
GLASS = ("glass", "#D8F4FA")
WOOD = ("oak", "#B88450")

WIDTH = 2600
DEPTH = 1650
HEIGHT = 2450


def build():
    parts = []
    with s3d.facets(12):
        # Wheels seated at z=0
        for side, wx in [("left", -780), ("right", 780)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_wheel_{side}", 420, 120), *RUBBER),
                x=wx,
                y=-620,
                z=210,
                rx=90,
            )
            parts.append(wheel)

        # Rounded retro teardrop bar trailer body (2400 x 1420 x 1180 at z=240..1420)
        body = s3d.at(
            s3d.material(s3d.box("trailer_teardrop_body", 2400, 1420, 1180), *PINK),
            x=0,
            y=0,
            z=240,
        )
        parts.append(body)

        # Serving hatch counter shelf + chrome awning canopy
        counter = s3d.at(
            s3d.material(s3d.box("serving_counter_shelf", 1400, 260, 44), *WOOD),
            x=0,
            y=-820,
            z=920,
        )
        awning = s3d.at(
            s3d.material(s3d.box("chrome_awning_canopy", 1560, 420, 40), *CHROME),
            x=0,
            y=-880,
            z=1380,
        )
        parts.extend([counter, awning])

        # Blender station on counter
        blender = s3d.at(
            s3d.material(s3d.cylinder("counter_blender_jar", 180, 280), *GLASS),
            x=-420,
            y=-780,
            z=964,
        )
        parts.append(blender)

        # Roof neon palm sign (z=1420..2450)
        with s3d.facets(8):
            sign_post = s3d.at(
                s3d.material(s3d.cylinder("neon_palm_trunk", 90, 620), *CHROME),
                x=0,
                y=0,
                z=1420,
            )
            sign_glow = s3d.at(
                s3d.material(s3d.sphere("neon_palm_crown", 420), *CYAN),
                x=0,
                y=0,
                z=2030,
            )
            parts.extend([sign_post, sign_glow])

    return s3d.assembly("ev_festival_booth_neon_cocktail_trailer", *parts)
