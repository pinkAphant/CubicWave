"""Open-top scrap metal salvage skip bin overflowing with jagged rusty plates."""
import sand3d as s3d

BIN_W = 1840
BIN_D = 1280
BIN_H = 1120

METAL = ("painted_metal", "#585E54")
RUST = ("steel", "#744A36")
DARK = ("steel", "#36393E")


def build():
    parts = []
    # Bottom skid runners at z=0
    for sy in (-440, 440):
        runner = s3d.at(
            s3d.material(s3d.box(f"skid_runner_{sy}", BIN_W - 120, 90, 60), *DARK),
            y=sy,
            z=0,
        )
        parts.append(runner)

    # Ribbed trapezoid steel dumpster (1840 x 1280 x 940)
    with s3d.facets(8):
        lower = s3d.at(s3d.rect(BIN_W - 180, BIN_D - 180), z=60)
        upper = s3d.at(s3d.rect(BIN_W, BIN_D), z=1000)
        dumpster = s3d.material(s3d.loft("dumpster_body", lower, upper), *METAL)
        parts.append(dumpster)

    # Side lifting trunnion bars reaching exact X = +/-920
    for sx in (-1, 1):
        trunnion = s3d.at(
            s3d.material(s3d.box(f"trunnion_{sx}", 40, 260, 60), *DARK),
            x=sx * (BIN_W // 2 - 20),
            z=880,
        )
        parts.append(trunnion)

    # Overflowing jagged rusty steel plates & scrap reaching z=1120
    scrap_specs = [
        (-380, -180, 920, 520, 360, 120, -14, 18),
        (260, 140, 940, 480, 320, 140, 16, -22),
        (-120, 220, 960, 420, 280, 160, -10, 26),
        (180, -240, 900, 460, 260, 110, 20, -16),
        (0, 0, 980, 380, 340, 140, -18, 12),
    ]
    with s3d.facets(8):
        for i, (sx, sy, sz, sw, sd, sh, rx, ry) in enumerate(scrap_specs):
            plate = s3d.material(
                s3d.box(f"scrap_plate_{i}", sw, sd, sh),
                *(RUST if i % 2 == 0 else DARK),
            )
            plate = s3d.at(plate, x=sx, y=sy, z=sz, rx=rx, ry=ry)
            parts.append(plate)

    return s3d.assembly("junkyard_scrap_metal_bin_skip", *parts)
