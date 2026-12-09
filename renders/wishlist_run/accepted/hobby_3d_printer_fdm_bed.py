"""Open-frame FDM 3D printer with gantry and top filament spool (440x420x520 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#23262C")
GLASS = ("glass", "#DCEEF4")
BRASS = ("brass", "#D8A84E")
SPOOL = ("plastic", "#FF595E")
LCD = ("light", "#48E5FF")


def build():
    parts = []
    # Base box with recessed bed cavity
    base = s3d.at(s3d.material(s3d.box("printer_base", 440, 420, 120), *ALU), z=0)
    cavity = s3d.at(s3d.box("bed_cavity", 340, 320, 60), z=60)
    parts.append(s3d.cut(base, cavity))

    # Heated glass build plate seated on cavity floor
    parts.append(s3d.at(s3d.material(s3d.box("build_plate", 300, 280, 12), *GLASS), z=60))

    # Four corner extrusion columns
    for i, (x, y) in enumerate(((-200, -190), (200, -190), (-200, 190), (200, 190))):
        parts.append(s3d.at(s3d.material(s3d.box(f"column_{i}", 40, 40, 400), *ALU), x=x, y=y, z=120))

    # Top gantry beams
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam_f", 440, 40, 40), *ALU), y=-190, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam_b", 440, 40, 40), *ALU), y=190, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam_l", 40, 340, 40), *ALU), x=-200, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam_r", 40, 340, 40), *ALU), x=200, z=480))

    # X-axis rail + brass nozzle carriage
    parts.append(s3d.at(s3d.material(s3d.box("x_rail", 360, 20, 20), *ALU), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_carriage", 70, 60, 70), *ALU), z=250))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("brass_nozzle", 24, 30, d2=6), *BRASS), z=220))

    # Front LCD control panel
    parts.append(s3d.at(s3d.material(s3d.box("lcd_panel", 120, 16, 70), *LCD), y=-202, z=30))

    # Top filament spool
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filament_spool", 160, 60), *SPOOL), x=120, y=60, z=520))

    return s3d.assembly("hobby_3d_printer_fdm_bed", *parts)
