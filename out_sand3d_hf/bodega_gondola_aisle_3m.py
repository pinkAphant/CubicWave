"""bodega_gondola_aisle_3m — 3000x1100x1800 mm double-sided stocked grocery aisle gondola."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE4D3")
RUBBER = ("rubber", "#24262A")
YELLOW = ("plastic", "#E6B830")
GOODS = [("plastic", "#D94E3B"), ("plastic", "#2E86AB"), ("plastic", "#F2C14E"),
         ("plastic", "#4E9A51"), ("plastic", "#F5F1E6"), ("plastic", "#8E44AD")]


def build():
    parts = []
    # kick plinth + central spine wall embedded into the plinth
    parts.append(s3d.material(
        s3d.at(s3d.box("kick_plinth", 3000, 980, 160), z=0), *CREAM))
    parts.append(s3d.material(
        s3d.at(s3d.box("spine_wall", 2960, 60, 1650), z=150), *CREAM))
    # protruding rubber scuff rails
    for sy, tag in ((-1, "f"), (1, "b")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"scuff_rail_{tag}", 2800, 60, 60), y=sy * 520, z=60), *RUBBER))

    # 4 stepped shelf tiers per side with price channels + dense goods
    for sy, tag in ((-1, "f"), (1, "b")):
        for i in range(4):
            zc = 320 + i * 360
            depth = 500 - i * 60
            y = sy * (20 + depth / 2)
            parts.append(s3d.material(
                s3d.at(s3d.box(f"shelf_{tag}_{i}", 2940, depth, 24), y=y, z=zc), *CREAM))
            parts.append(s3d.material(
                s3d.at(s3d.box(f"price_channel_{tag}_{i}", 2940, 24, 34),
                       y=sy * (14 + depth), z=zc + 24), *YELLOW))
            for j in range(11):
                x = -1320 + j * 265
                kind, col = GOODS[(i * 5 + j) % len(GOODS)]
                h = 180 + ((i * 7 + j * 13) % 5) * 30
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"goods_{tag}_{i}_{j}", 150, 130, h), x=x, y=y, z=zc + 24), kind, col))
    return s3d.assembly("bodega_gondola_aisle_3m", *parts)
