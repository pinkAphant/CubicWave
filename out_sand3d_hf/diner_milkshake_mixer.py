"""Retro diner triple-spindle countertop milkshake malt mixer with 3 steel cups."""
import sand3d as s3d

MINT = ("painted_metal", "#9ED8C2")
CHROME = ("chrome", "#D8DEE4")
STEEL = ("brushed_steel", "#D4DCE2")


def build():
    parts = []
    # Heavy splayed cast base (340 x 260 x 44 at z=0..44)
    parts.append(s3d.at(s3d.material(s3d.box("mixer_base", 340, 260, 44), *MINT), z=0))

    # Rear angled motor column (z=44..424)
    parts.append(s3d.at(s3d.material(s3d.box("motor_column", 260, 100, 380), *MINT), y=66, z=44))

    # Streamlined 3-head motor hood (z=414..500) + chrome accent strip
    parts.append(s3d.at(s3d.material(s3d.box("motor_hood", 320, 180, 86), *MINT), y=-10, z=414))
    parts.append(s3d.at(s3d.material(s3d.box("hood_chrome_trim", 324, 14, 20), *CHROME), y=-98, z=446))

    # Three vertical chrome spindle shafts & tapered brushed_steel malt mixing cups
    with s3d.facets(12):
        for i, cx in enumerate((-100, 0, 100), 1):
            cup = s3d.material(s3d.cone(f"malt_cup_{i}", 74, 170, d2=100), *STEEL)
            spindle = s3d.material(s3d.cylinder(f"spindle_shaft_{i}", 14, 220), *CHROME)
            parts.append(s3d.at(cup, x=cx, y=-46, z=44))
            parts.append(s3d.at(spindle, x=cx, y=-46, z=200))

    return s3d.assembly("diner_milkshake_mixer", *parts)
