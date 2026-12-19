"""1980s fishtail street skateboard seated at z=0."""
import sand3d as s3d

BIRCH = ("birch", "#B88854")
PINK = ("plastic", "#D8428A")
ALU = ("aluminium", "#C4CCD2")
MINT = ("plastic", "#42E8A8")


def build():
    parts = []
    # Wide 80s fishtail deck seated on trucks at z=60
    deck = s3d.at(s3d.material(s3d.box("fishtail_deck", 240, 820, 16), *BIRCH), z=60)
    parts.append(deck)

    # Pink bottom rails along deck edges
    for sx in (-1, 1):
        rail = s3d.at(s3d.material(s3d.box(f"pink_rail_{sx}", 16, 720, 12), *PINK), x=sx * 112, z=54)
        parts.append(rail)

    # Twin kicktail nose & tail wedges
    for sy in (-1, 1):
        tail = s3d.at(s3d.material(s3d.box(f"kicktail_{sy}", 220, 120, 24), *BIRCH), y=sy * 350, z=76)
        parts.append(tail)

    # Aluminium kingpin trucks
    with s3d.facets(8):
        for sy in (-1, 1):
            hanger = s3d.at(s3d.material(s3d.box(f"truck_hanger_{sy}", 180, 48, 48), *ALU), y=sy * 260, z=12)
            axle = s3d.at(s3d.material(s3d.cylinder(f"truck_axle_{sy}", 14, 240), *ALU), x=-120, y=sy * 260, z=34, ry=90)
            parts.extend([hanger, axle])

            # Wide mint urethane wheels (d=68, z=0..68)
            for sx in (-1, 1):
                wh = s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 68, 48), *MINT), x=sx * 92 - 24, y=sy * 260, z=34, ry=90)
                parts.append(wh)

    return s3d.assembly("skate_retro_fishtail_board", *parts)
