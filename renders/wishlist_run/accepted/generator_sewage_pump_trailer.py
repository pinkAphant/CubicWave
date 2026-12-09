"""Towable trash/dewatering centrifugal pump trailer with diesel engine cage."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
GREEN = ("painted_metal", "#385E46")
RED = ("painted_metal", "#B82E26")
RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#B8C0C8")

W, D, H = 1420, 2250, 1420


def build():
    parts = []
    # Wheeled steel chassis (1420 x 2250 x 240)
    for sx in (-620, 620):
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trailer_wheel_{sx}", 420, 120), *RUBBER), x=sx, y=-200, z=210, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("trailer_deck", W, D, 120), *STEEL), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("tow_tongue", 80, 620, 80), *STEEL), y=-880, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("jockey_wheel", 160, 160, 240), *RUBBER), x=480, y=-980, z=0))

    # Diesel engine cage (left)
    parts.append(s3d.at(s3d.material(s3d.box("diesel_engine_block", 480, 720, 520), *GREEN), x=-340, y=120, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("exhaust_muffler", 180, 240, 360), *STEEL), x=-340, y=420, z=880))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_filter", 220, 280), *ALU), x=-340, y=-120, z=880))

    # Large volute cast-iron pump (right)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_volute", 620, 340), *RED), x=320, y=120, z=720, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("suction_flange", 260, 120), *RED), x=660, y=120, z=720, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("discharge_pipe", 180, 520), *RED), x=320, y=120, z=980))

    return s3d.assembly("generator_sewage_pump_trailer", *parts)
