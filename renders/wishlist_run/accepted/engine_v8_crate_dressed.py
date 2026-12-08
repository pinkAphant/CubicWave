"""Dressed V8 crate engine on shipping cradle seated at z=0."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D84824")
ALU = ("aluminium", "#C4CCD2")
BLACK = ("painted_metal", "#22252A")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Shipping cradle base at z=0
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_leg_{sx}", 40, 40, 180), *BLACK), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 780, 220, 40), *BLACK), x=0, y=0, z=160))

    # Cast V8 block
    block = s3d.at(s3d.material(s3d.box("v8_block", 220, 620, 320), *ORANGE), x=0, y=0, z=200)
    parts.append(block)

    # Ribbed valve covers
    for sx in (-140, 140):
        cover = s3d.at(s3d.material(s3d.box(f"valve_cover_{sx}", 80, 560, 60), *ALU), x=sx, y=0, z=520)
        parts.append(cover)

    # Intake manifold + round air cleaner
    parts.append(s3d.at(s3d.material(s3d.box("intake_manifold", 160, 480, 120), *ALU), x=0, y=0, z=520))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_cleaner", 340, 140), *CHROME), x=0, y=0, z=640))

    # Tubular exhaust headers
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"header_pipe_{sx}", 40, 520, 40), *CHROME), x=sx, y=0, z=320))

    # Front belt pulleys
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_pulley", 140, 40), *BLACK), x=0, y=-330, z=260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_pump", 110, 40), *BLACK), x=0, y=-330, z=440, rx=90))

    return s3d.assembly("engine_v8_crate_dressed", *parts)
