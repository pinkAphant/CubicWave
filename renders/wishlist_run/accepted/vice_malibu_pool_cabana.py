"""Vice City C12 club_malibu pool cabana seated at z=0: midnight navy (#1b2440) and hot pink (#ff4d8d) beachfront pool cabana pavilion with louvered sides and striped roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
CYAN = ("painted_metal", "#22D3EE")
CONCRETE = ("concrete", "#D8D4C8")
STEEL = ("steel", "#23272E")

W, D, H = 1800, 2200, 2250


def build():
    parts = []
    # Concrete poolside deck pad (z=0..120)
    deck = s3d.material(s3d.box("pool_deck_pad", W, D, 120), *CONCRETE)
    parts.append(deck)

    # 4 corner steel columns (z=120..2020)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                col = s3d.at(
                    s3d.material(s3d.cylinder(f"cabana_col_{sx}_{sy}", 90, 1900), *STEEL),
                    x=sx * (W // 2 - 120),
                    y=sy * (D // 2 - 120),
                    z=120,
                )
                parts.append(col)

    # Louvered side screens on -X and +X (z=120..1400)
    for sx in (-1, 1):
        for sz in range(0, 1280, 220):
            slat = s3d.at(
                s3d.material(s3d.box(f"louver_{sx}_{sz}", 40, D - 240, 120), *NAVY),
                x=sx * (W // 2 - 120),
                y=0,
                z=240 + sz,
            )
            parts.append(slat)

    # Striped pitched roof (z=2020..2250)
    roof_base = s3d.at(
        s3d.material(s3d.box("roof_navy_base", W, D, 80), *NAVY),
        z=2020,
    )
    roof_ridge = s3d.at(
        s3d.material(s3d.box("roof_pink_ridge", W - 200, D - 200, 150), *PINK),
        z=2100,
    )
    parts.extend([roof_base, roof_ridge])

    # Central poolside chaise lounge + neon cyan side table
    chaise = s3d.at(
        s3d.material(s3d.box("pool_chaise", 700, 1500, 320), *PINK),
        x=-200,
        y=0,
        z=120,
    )
    with s3d.facets(8):
        table = s3d.at(
            s3d.material(s3d.cylinder("neon_side_table", 360, 480), *CYAN),
            x=450,
            y=200,
            z=120,
        )
    parts.extend([chaise, table])

    return s3d.assembly("vice_malibu_pool_cabana", *parts)
