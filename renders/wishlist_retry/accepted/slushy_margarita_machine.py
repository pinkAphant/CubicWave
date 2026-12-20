"""Twin-bowl frozen margarita brushed-steel bar machine with dual slush hoppers."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
GLASS = ("glass", "#D8EEF4")
GREEN = ("light", "#34E860")
PINK = ("light", "#FF4E8A")
CHROME = ("chrome", "#D0D6DC")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Brushed-steel base plinth (440 x 480 x 120 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("machine_base", 440, 480, 120), *STEEL), z=0))

    # Central brushed-steel tower (z=120..740)
    parts.append(s3d.at(s3d.material(s3d.box("center_tower", 120, 160, 620), *STEEL), z=120))

    # Twin glass hoppers with green and pink slush fills
    with s3d.facets(12):
        for side, sx, slush_mat in (("left", -140, GREEN), ("right", 140, PINK)):
            hopper = s3d.at(s3d.material(s3d.cylinder(f"glass_hopper_{side}", 180, 320), *GLASS), x=sx, z=260)
            fill = s3d.at(s3d.material(s3d.cylinder(f"slush_fill_{side}", 156, 220), *slush_mat), x=sx, z=270)
            lid = s3d.at(s3d.material(s3d.cylinder(f"hopper_lid_{side}", 190, 24), *CHROME), x=sx, z=580)
            parts.extend([hopper, fill, lid])

    # Twin chrome dispensing taps on front face
    with s3d.facets(8):
        for side, sx in (("left", -110), ("right", 110)):
            tap = s3d.at(s3d.material(s3d.cylinder(f"dispense_tap_{side}", 36, 110), *CHROME), x=sx, y=-80, z=180)
            parts.append(tap)

    return s3d.assembly("slushy_margarita_machine", *parts)
