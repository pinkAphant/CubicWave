"""1980s roll-feed architectural pen plotter on wheeled H-stand."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
CREAM = ("painted_metal", "#D4CFC4")
DARK = ("plastic", "#24262A")
PAPER = ("plastic", "#F2EFE6")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Wheeled H-stand (1150 x 740 x 1080)
    for sx in (-535, 535):
        for sy in (-330, 330):
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 48, 40), *RUBBER), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}", 44, 44, 820), *STEEL), x=sx, y=0, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_foot_{sx}", 44, 680, 44), *STEEL), x=sx, y=0, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 1070, 44, 44), *STEEL), x=0, y=0, z=420))

    # Wide-format gantry beam + paper bed
    parts.append(s3d.at(s3d.material(s3d.box("plotter_bed", 1150, 740, 64), *CREAM), x=0, y=0, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("plotter_paper", 1040, 620, 12), *PAPER), x=0, y=0, z=924))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam", 1120, 72, 72), *CREAM), x=0, y=120, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_rail", 1120, 72, 72), *CREAM), x=0, y=-120, z=936))

    # Sliding 8-pen turret
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pen_turret", 110, 68), *DARK), x=-180, y=0, z=936))
    # Paper catch basket under bed
    parts.append(s3d.at(s3d.material(s3d.box("catch_basket", 960, 560, 120), *DARK), x=0, y=0, z=740))

    return s3d.assembly("retro_drafting_plotter_flatbed", *parts)
