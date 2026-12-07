"""C12 3 m heavy selective warehouse pallet racking bay."""
import sand3d as s3d

TEAL = ("painted_metal", "#1F5E78")
ORANGE = ("painted_metal", "#E65A1C")
GALV = ("brushed_steel", "#9EA6AE")

W = 3000
D = 1100
H = 3600


def build():
    parts = []

    for sx in (-1, 1):
        fx = sx * (W // 2 - 60)
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"upright_post_{sx}_{sy}", 80, 80, H - 16), *TEAL),
                x=fx,
                y=sy * (D // 2 - 40),
                z=16,
            )
            footplate = s3d.at(
                s3d.material(s3d.box(f"anchor_footplate_{sx}_{sy}", 120, 80, 18), *TEAL),
                x=fx,
                y=sy * (D // 2 - 40),
                z=0,
            )
            parts.extend([post, footplate])

        for bz in (200, 1100, 2000, 2900, 3540):
            h_brace = s3d.at(
                s3d.material(s3d.box(f"truss_h_{sx}_{bz}", 40, D - 80, 40), *TEAL),
                x=fx,
                y=0,
                z=bz,
            )
            parts.append(h_brace)

        for i, bz in enumerate((200, 1020, 1840, 2660)):
            diag = s3d.at(
                s3d.material(s3d.box(f"truss_diag_{sx}_{i}", 36, 36, 980), *TEAL),
                x=fx,
                y=330 if i % 2 == 0 else -330,
                z=bz,
                rx=42 if i % 2 == 0 else -42,
            )
            parts.append(diag)

    for bz in (1100, 2250, 3400):
        for sy in (-1, 1):
            beam = s3d.at(
                s3d.material(s3d.box(f"load_beam_{bz}_{sy}", W - 160, 65, 110), *ORANGE),
                x=0,
                y=sy * (D // 2 - 40),
                z=bz - 110,
            )
            parts.append(beam)

        for dx in range(-1200, 1201, 300):
            deck_bar = s3d.at(
                s3d.material(s3d.box(f"deck_rib_{bz}_{dx}", 28, D - 60, 22), *GALV),
                x=dx,
                y=0,
                z=bz - 12,
            )
            parts.append(deck_bar)

        for sy in (-320, 0, 320):
            cross_wire = s3d.at(
                s3d.material(s3d.box(f"deck_wire_{bz}_{sy}", W - 200, 16, 12), *GALV),
                x=0,
                y=sy,
                z=bz,
            )
            parts.append(cross_wire)

    return s3d.assembly("ind_pallet_rack_bay_3m", *parts)
