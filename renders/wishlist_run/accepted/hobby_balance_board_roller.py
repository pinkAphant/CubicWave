"""Wooden surf/skate balance board perched atop a cork roller cylinder (760x280x145mm)."""
import sand3d as s3d

BIRCH = ("birch", "#D9BA8C")
RUBBER = ("rubber", "#1E2024")
BARK = ("bark", "#B58352")


def build():
    parts = []
    # Cork roller cylinder (110mm dia, 280mm long) at z=0..110
    with s3d.facets(12):
        roller = s3d.at(
            s3d.material(s3d.cylinder("cork_roller", 110, 280), *BARK),
            x=-140,
            y=0,
            z=55,
            ry=90,
        )
        parts.append(roller)

    # Curved birch deck (760 x 280 x 24) at z=110..134
    deck = s3d.at(
        s3d.material(s3d.box("birch_deck", 760, 280, 24), *BIRCH),
        x=0,
        y=0,
        z=110,
    )
    parts.append(deck)

    # Rubber grip strips on top (z=134..145)
    for i, gx in enumerate((-240, 240)):
        grip = s3d.at(
            s3d.material(s3d.box(f"grip_strip_{i}", 120, 240, 11), *RUBBER),
            x=gx,
            y=0,
            z=134,
        )
        parts.append(grip)

    return s3d.assembly("hobby_balance_board_roller", *parts)
