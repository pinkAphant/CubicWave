"""Volcanic Fire Demon Idol 760x760x1680 mm seated at z=0: dark basalt rock spire with fanged volcanic face and glowing lava mouth."""
import sand3d as s3d

ROCK = ("rock", "#282428")
ROCK_DARK = ("rock", "#1C191E")
LAVA = ("light", "#FF4418")
EMBER = ("light", "#FFAA22")


def build():
    parts = []
    with s3d.facets(8):
        # 8-facet jagged basalt spire (d=760 at z=0)
        spire = s3d.at(s3d.cone("basalt_spire", 760, 1680, d2=120), z=0)
        parts.append(s3d.material(spire, *ROCK))

        # protruding basalt brow ridge
        brow = s3d.at(s3d.chamfer(s3d.box("brow_ridge", 560, 140, 110), 20), y=-250, z=1080)
        parts.append(s3d.material(brow, *ROCK_DARK))

        # glowing lava mouth cavity
        mouth = s3d.at(s3d.box("lava_mouth", 340, 120, 180), y=-270, z=760)
        parts.append(s3d.material(mouth, *LAVA))

        # fangs: 4 upper + 4 lower
        for i in range(4):
            fx = -120 + i * 80
            fang_u = s3d.at(s3d.cone(f"fang_u_{i}", 56, 110, d2=8), x=fx, y=-300, z=850, rx=180)
            fang_l = s3d.at(s3d.cone(f"fang_l_{i}", 56, 110, d2=8), x=fx, y=-300, z=760)
            parts.append(s3d.material(fang_u, *ROCK_DARK))
            parts.append(s3d.material(fang_l, *ROCK_DARK))

        # glowing ember eyes
        for sx in (-140, 140):
            eye = s3d.at(s3d.sphere(f"ember_eye_{sx}", 90), x=sx, y=-270, z=1220)
            parts.append(s3d.material(eye, *EMBER))

    return s3d.assembly("totem_volcanic_fire_idol", *parts)
