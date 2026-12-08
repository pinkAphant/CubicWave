"""Retro chrome cone-base fiber-optic centerpiece lamp seated at z=0 with fanned glowing spray."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLOW_PINK = ("light", "#FF66C4")
GLOW_CYAN = ("light", "#42E8FF")
GLOW_LIME = ("light", "#8CFF42")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.cone("chrome_cone_base", 140, 110, d2=48)
        parts.append(s3d.at(s3d.material(base, *CHROME), z=0))

        # Fanned glowing fiber-optic spray (300 mm tall)
        for i, (dx, dy, h, mat) in enumerate((
            (0, 0, 230, GLOW_PINK),
            (-22, -14, 190, GLOW_CYAN),
            (22, 14, 190, GLOW_LIME),
            (-14, 22, 170, GLOW_PINK),
            (14, -22, 170, GLOW_CYAN),
        )):
            fiber = s3d.cylinder(f"fiber_strand_{i}", 10, h)
            parts.append(s3d.at(s3d.material(fiber, *mat), x=dx, y=dy, z=110))

    return s3d.assembly("fx_fiber_optic_lamp", *parts)
