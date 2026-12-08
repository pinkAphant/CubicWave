"""Wrought-iron firewood log rack with stacked split logs and 4 hearth tools."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
BARK = ("bark", "#5A3820")
HEART = ("oak", "#C88A4E")

W, D, H = 480, 360, 740


def build():
    parts = []
    # Wrought-iron curved cradle frame (480 x 360 x 420)
    for sx in (-228, 228):
        for sy in (-168, 168):
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_post_{sx}_{sy}", 24, 24, 420), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 480, 360, 24), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_l", 24, 360, 24), *STEEL), x=-228, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_r", 24, 360, 24), *STEEL), x=228, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_back", 480, 24, 24), *STEEL), y=168, z=400))

    # Stacked split logs inside cradle
    with s3d.facets(8):
        for i, (lx, ly, lz) in enumerate(((-110, -60, 24), (0, -60, 24), (110, -60, 24), (-55, 50, 24), (55, 50, 24), (0, -5, 156))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"log_bark_{i}", 110, 260), *BARK), x=lx, y=ly, z=lz, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"log_end_{i}", 96, 12), *HEART), x=lx, y=ly - 130, z=lz, rx=90))

    # Hanging poker, shovel, brush, and tongs on back rail (z = 420..740)
    parts.append(s3d.at(s3d.material(s3d.box("tool_poker", 16, 16, 320), *STEEL), x=-150, y=168, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("tool_shovel", 90, 16, 280), *STEEL), x=-50, y=168, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("tool_brush", 70, 40, 260), *BARK), x=50, y=168, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("tool_tongs", 24, 24, 300), *STEEL), x=150, y=168, z=420))

    return s3d.assembly("cozy_fireplace_log_holder_tools", *parts)
