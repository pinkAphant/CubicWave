"""Jagged glass-backed lightning bolt neon sign with electric cyan core."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
GLASS = ("glass", "#D4EEF4")
CYAN = ("light", "#50E4FF")


def build():
    base = s3d.at(s3d.material(s3d.box("sign_base", 220, 140, 24), *STEEL), z=0)
    stem = s3d.at(s3d.material(s3d.box("sign_stem", 32, 32, 126), *STEEL), z=24)
    backing = s3d.at(s3d.material(s3d.box("glass_backing", 340, 16, 470), *GLASS), z=150)
    bolt_pts = [
        (45, 420),
        (-75, 220),
        (-5, 220),
        (-45, 20),
        (75, 260),
        (5, 260),
    ]
    with s3d.facets(6):
        bolt = s3d.at(
            s3d.material(s3d.extrude("lightning_core", s3d.poly(bolt_pts), 28), *CYAN),
            y=-8,
            z=0,
            rx=90,
        )
    return s3d.assembly("neon_sign_lightning_bolt", base, stem, backing, bolt)
