"""820x880x1080 mm blown drag-race V8 engine seated at z=0."""
import sand3d as s3d

WIDTH = 820
DEPTH = 880
HEIGHT = 1080

BLOCK_MAT = ("painted_metal", "#26282C")
ALU = ("aluminium", "#C8D0D6")
CHROME = ("chrome", "#CFD6DC")
BELT_MAT = ("rubber", "#1E2024")
BRASS = ("brass", "#D4AA46")


def build():
    parts = []
    # Engine oil pan + stand cradle seated at z=0
    oil_pan = s3d.at(s3d.material(s3d.chamfer(s3d.box("v8_oil_pan", 420, 620, 140), 16), *BLOCK_MAT), z=0)
    block = s3d.at(s3d.material(s3d.chamfer(s3d.box("v8_engine_block", 480, 680, 290), 18), *BLOCK_MAT), z=140)
    parts.extend([oil_pan, block])

    # V-angled cylinder heads and ribbed valve covers
    for i, sx in enumerate((-1, 1)):
        head = s3d.at(
            s3d.material(s3d.chamfer(s3d.box("cyl_head_%d" % i, 180, 640, 130), 12), *ALU),
            x=sx * 246,
            z=340,
            ry=sx * 42,
        )
        cover = s3d.at(
            s3d.material(s3d.chamfer(s3d.box("valve_cover_%d" % i, 150, 610, 68), 10), *CHROME),
            x=sx * 316,
            z=440,
            ry=sx * 42,
        )
        parts.extend([head, cover])

    # Intake manifold + towering Roots supercharger + pulleys + drive belt
    intake = s3d.at(s3d.material(s3d.box("intake_manifold", 280, 560, 110), *ALU), z=430)
    blower = s3d.at(s3d.material(s3d.chamfer(s3d.box("roots_supercharger", 310, 500, 210), 22), *ALU), z=540)
    parts.extend([intake, blower])

    with s3d.facets(12):
        # Crank pulley + blower pulley + toothed Gilmer belt
        crank_pulley = s3d.at(s3d.material(s3d.cylinder("crank_pulley", 150, 120), *ALU), y=-460, z=210, rx=-90)
        blower_pulley = s3d.at(s3d.material(s3d.cylinder("blower_pulley", 136, 120), *ALU), y=-460, z=640, rx=-90)
        belt = s3d.at(s3d.material(s3d.box("supercharger_belt", 146, 56, 460), *BELT_MAT), y=-408, z=200)
        snout = s3d.at(s3d.material(s3d.cylinder("blower_snout", 96, 290), *ALU), y=-540, z=640, rx=-90)
        parts.extend([crank_pulley, blower_pulley, belt, snout])

        # Triple-butterfly bug-catcher chrome scoop
        scoop_base = s3d.at(s3d.material(s3d.chamfer(s3d.box("scoop_plenum", 290, 420, 140), 18), *CHROME), y=20, z=750)
        scoop_hat = s3d.at(s3d.material(s3d.chamfer(s3d.box("scoop_hat", 310, 460, 190), 22), *CHROME), y=0, z=890)
        parts.extend([scoop_base, scoop_hat])
        for i, bx in enumerate((-92, 0, 92)):
            bfly = s3d.at(s3d.material(s3d.cylinder("butterfly_valve_%d" % i, 78, 22), *BRASS), x=bx, y=-230, z=985, rx=90)
            parts.append(bfly)

    return s3d.assembly("engine_blower_supercharged_v8", *parts)
