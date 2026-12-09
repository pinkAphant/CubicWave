"""Pop-art plastic neon lips sign seated at z=0 with sculpted hot-pink cupid-bow outline."""
import sand3d as s3d

PLASTIC = ("plastic", "#202328")
NEON_PINK = ("light", "#ff2e63")
NEON_CYAN = ("light", "#22e8e8")


def build():
    parts = []
    # Weighted plinth base seated at z=0
    base = s3d.at(s3d.material(s3d.box("sign_plinth_base", 220, 120, 24), *PLASTIC), y=10, z=0)
    parts.append(base)

    # Backing plaque
    plaque = s3d.at(s3d.material(s3d.box("sign_backing_plaque", 560, 24, 340), *PLASTIC), y=20, z=0)
    parts.append(plaque)

    # Sculpted hot-pink cupid-bow neon lip outline (top + bottom curves)
    with s3d.facets(8):
        top_lip = s3d.at(
            s3d.material(s3d.torus("neon_cupid_bow_top", 220, 22), *NEON_PINK),
            y=-12, z=170, rx=90,
        )
        bot_lip = s3d.at(
            s3d.material(s3d.torus("neon_lower_lip", 220, 22), *NEON_PINK),
            y=-12, z=170, rx=90,
        )
        parts.extend([top_lip, bot_lip])

        # Cyan neon corner accents
        for sx in (-240, 240):
            accent = s3d.at(
                s3d.material(s3d.box(f"neon_corner_accent_{sx}", 24, 24, 120), *NEON_CYAN),
                x=sx, y=-12, z=110,
            )
            parts.append(accent)

    return s3d.assembly("neon_sign_lips_kiss", *parts)
