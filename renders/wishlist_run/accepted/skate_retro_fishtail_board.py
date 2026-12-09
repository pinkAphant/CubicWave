"""1980s fishtail street skateboard seated at z=0."""
import sand3d as s3d

BIRCH = ("birch", "#B88854")
PINK = ("plastic", "#D8428A")
ALU = ("aluminium", "#C4CCD2")
MINT = ("plastic", "#42E8A8")


def build():
    parts = []
    # 4 chunky 12-gon urethane wheels (240 mm wide) at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wh = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 60, 44), *MINT),
                    x=sx * 98,
                    y=sy * 270,
                    z=30,
                    ry=90,
                )
                parts.append(wh)

    # Twin aluminium kingpin trucks (z=60..100)
    for sy in (-1, 1):
        hanger = s3d.at(
            s3d.material(s3d.box(f"truck_hanger_{sy}", 180, 44, 40), *ALU),
            y=sy * 270,
            z=60,
        )
        baseplate = s3d.at(
            s3d.material(s3d.box(f"truck_base_{sy}", 80, 76, 10), *ALU),
            y=sy * 270,
            z=90,
        )
        parts.extend([hanger, baseplate])

    # Birch kicktail deck (z=100..116) + pink bottom rails (z=84..100)
    deck = s3d.at(s3d.material(s3d.box("birch_deck", 210, 820, 16), *BIRCH), z=100)
    parts.append(deck)

    for sx in (-1, 1):
        rail = s3d.at(
            s3d.material(s3d.box(f"pink_rail_{sx}", 16, 760, 16), *PINK),
            x=sx * 97,
            z=84,
        )
        parts.append(rail)

    return s3d.assembly("skate_retro_fishtail_board", *parts)
