"""Heavy galvanized van contractor ladder rack with rear loading roller and side stops (1420x1950x245 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#969CA2")
RUBBER = ("rubber", "#242628")


def build():
    parts = []
    for sx in (-670, 670):
        for sy in (-780, 0, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"stanchion_{sx}_{sy}", 34, 48, 130), *GALV), x=sx, y=sy, z=0))
    # 4 heavy crossbeams + vertical ladder stops
    for sy in (-780, -260, 260, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"beam_{sy}", 1400, 48, 36), *GALV), y=sy, z=126))
    for sx in (-670, 670):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 30, 1850, 30), *GALV), x=sx, z=126))
        for sy in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"stop_{sx}_{sy}", 22, 34, 90), *GALV), x=sx, y=sy, z=155))
    # Rear loading roller bar
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rear_roller", 52, 1320), *RUBBER), x=-660, y=940, z=145, ry=90))
    asm = s3d.assembly("roof_rack_contractor_ladder", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
