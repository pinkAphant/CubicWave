"""bathroom_scale_digital_glass — 300x300x28 mm slim tempered-glass digital scale."""
import sand3d as s3d

RUBBER = ("rubber", "#2A2E33")
GLASS = ("glass", "#D6E6EB")
STEEL = ("brushed_steel", "#AEB5BC")
LCD = ("light", "#7AD6F0")


def build():
    parts = []
    # four circular rubber sensor feet
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.box("sensor_foot", 44, 44, 10), x=sx * 112, y=sy * 112, z=0), *RUBBER))
    # tempered glass platform
    deck = s3d.at(s3d.material(
        s3d.box("glass_deck", 300, 300, 10), *GLASS, opacity=0.65), z=10)
    parts.append(deck)
    # twin brushed-steel electrode strips
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"electrode_{tag}", 96, 190, 8), x=sx * 70, z=20), *STEEL))
    # inset LCD readout at the +Y top edge, framed by four rubber strips
    for x, y, w, d, tag in (
            (0, 145, 100, 8, "t"), (0, 103, 100, 8, "b"),
            (-44, 124, 8, 34, "l"), (44, 124, 8, 34, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"lcd_frame_{tag}", w, d, 8), x=x, y=y, z=20), *RUBBER))
    lcd = s3d.material(
        s3d.at(s3d.box("lcd_screen", 86, 34, 6), y=124, z=22), *LCD)
    parts.append(lcd)
    return s3d.assembly("bathroom_scale_digital_glass", *parts)
