"""Benchtop PCB solder-reclaimer hotplate station with glowing ceramic deck and drip trough."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
HEATER = ("light", "#FF5522")
BRUSHED = ("brushed_steel", "#969CA2")
DARK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Slanted ventilated steel housing (640 x 480 x 420)
    base_plate = s3d.at(s3d.material(s3d.box("station_base_plate", 640, 480, 24), *STEEL), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("station_back_wall", 640, 24, 396), *STEEL), y=228, z=24)
    left_wall = s3d.at(s3d.material(s3d.box("station_left_wall", 24, 456, 396), *STEEL), x=-308, z=24)
    right_wall = s3d.at(s3d.material(s3d.box("station_right_wall", 24, 456, 396), *STEEL), x=308, z=24)
    top_deck = s3d.at(s3d.material(s3d.box("station_top_deck", 640, 480, 24), *STEEL), z=396)
    parts.extend([base_plate, back_wall, left_wall, right_wall, top_deck])

    # Glowing ceramic heater deck + raised heater bars
    heater_deck = s3d.at(s3d.material(s3d.box("ceramic_heater_deck", 420, 280, 18), *HEATER), x=-60, z=24)
    parts.append(heater_deck)
    for i, hy in enumerate((-80, 0, 80)):
        bar = s3d.at(s3d.material(s3d.box(f"heater_bar_{i}", 380, 16, 12), *DARK), x=-60, y=hy, z=42)
        parts.append(bar)

    # Angled brushed-steel molten-solder drip trough
    trough_outer = s3d.at(s3d.material(s3d.box("solder_drip_trough", 140, 260, 48), *BRUSHED), x=210, y=-40, z=24)
    trough_cut = s3d.at(s3d.box("trough_cavity", 116, 236, 36), x=210, y=-40, z=36)
    trough = s3d.cut(trough_outer, trough_cut)
    parts.append(trough)

    # Analog dial gauge on front face
    with s3d.facets(10):
        dial = s3d.at(s3d.material(s3d.cylinder("temp_dial_gauge", 64, 20), *BRUSHED), x=210, y=-228, z=220, rx=90)
        parts.append(dial)

    return s3d.assembly("recycler_chip_solder_reclaimer", *parts)
