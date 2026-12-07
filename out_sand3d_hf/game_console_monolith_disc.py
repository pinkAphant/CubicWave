"""2000s matte-black stepped horizontal disc game console with prismatic disc_tray_slide."""
import sand3d as s3d

BLACK_PLASTIC = ("plastic", "#1D2025")
PORT_DARK = ("plastic", "#111317")
LED_BLUE = ("light", "#2F8BFF")
LED_GREEN = ("light", "#2CE06E")


def build():
    parts = []
    # Recessed lower half overhang (z = 0..34)
    lower_slab = s3d.at(s3d.material(s3d.box("lower_chassis", 280, 164, 34), *BLACK_PLASTIC), y=6, z=0)
    parts.append(lower_slab)

    # Upper main slab (z = 34..68)
    upper_slab = s3d.at(s3d.material(s3d.box("upper_chassis", 300, 184, 34), *BLACK_PLASTIC), z=34)
    parts.append(upper_slab)

    # Crisp ribbed top ventilation grooves (>= 10 mm solid ribs, z = 68..78)
    for i, ry in enumerate((-60, -24, 12, 48), 1):
        rib = s3d.material(s3d.box(f"top_rib_{i}", 284, 16, 10), *BLACK_PLASTIC)
        parts.append(s3d.at(rib, y=ry, z=68))

    # Two front controller port wells (on lower_chassis front y = -76)
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_port_1", 44, 12, 18), *PORT_DARK), x=-80, y=-78, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_port_2", 44, 12, 18), *PORT_DARK), x=-24, y=-78, z=10))

    # Glowing azure and green power/eject LED pips on front right (y = -92)
    parts.append(s3d.at(s3d.material(s3d.box("led_eject", 10, 10, 10), *LED_BLUE), x=108, y=-90, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("led_power", 10, 10, 10), *LED_GREEN), x=126, y=-90, z=48))

    # Front sliding optical disc tray on prismatic joint `disc_tray_slide`
    tray = s3d.at(s3d.material(s3d.box("optical_disc_tray", 124, 156, 12), *PORT_DARK), x=-66, y=-18, z=42)
    parts.append(s3d.joint("disc_tray_slide", tray, on=s3d.bbox(upper_slab, "-Y"), kind="prismatic", axis="Y", range=(-115, 0)))

    return s3d.assembly("game_console_monolith_disc", *parts)
