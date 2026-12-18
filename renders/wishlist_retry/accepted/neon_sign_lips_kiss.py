"""Pop-art plastic neon lips sign seated at z=0 with sculpted hot-pink cupid-bow outline."""
import sand3d as s3d

WIDTH = 560
DEPTH = 65
HEIGHT = 340

PLASTIC = ("plastic", "#202328")
NEON_PINK = ("light", "#ff2e63")


def build():
    # Base plinth seated at z=0
    plinth = s3d.at(
        s3d.material(s3d.box("sign_plinth", WIDTH, DEPTH, 24), *PLASTIC),
        z=0,
    )

    # Twin sculpted neon lip tubes (upper and lower)
    with s3d.facets(8):
        upper_lip = s3d.at(
            s3d.material(s3d.torus("upper_lip_neon", 220, 24), *NEON_PINK),
            x=0,
            y=0,
            z=190,
            rx=90,
        )
        lower_lip = s3d.at(
            s3d.material(s3d.torus("lower_lip_neon", 220, 24), *NEON_PINK),
            x=0,
            y=0,
            z=120,
            rx=90,
        )

    # Center heart connector tying upper and lower lips together
    heart = s3d.at(
        s3d.material(s3d.box("lip_heart_connector", 48, 28, 90), *NEON_PINK),
        x=0,
        y=0,
        z=120,
    )

    return s3d.assembly("neon_sign_lips_kiss", plinth, upper_lip, lower_lip, heart)
