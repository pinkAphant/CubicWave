"""Five-string resonator banjo on floor stand (340x280x980mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE4")
CHROME = ("chrome", "#DCE2E8")
WALNUT = ("walnut", "#5A3820")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(8):
        # Floor stand base + cradle
        parts.append(s3d.material(s3d.cylinder("stand_base", 220, 24), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 36, 120), *STEEL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_cradle", 260, 30), *STEEL), z=144))
        # Walnut rim + ceramic drum head + chrome tension hoop
        parts.append(s3d.at(s3d.material(s3d.cylinder("banjo_rim", 280, 110), *WALNUT), z=174))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head", 268, 14), *CERAMIC), z=284))
        parts.append(s3d.at(s3d.material(s3d.torus("tension_hoop", 272, 16), *CHROME), z=280))
        # 16 bracket hooks around the rim
        for i in range(16):
            parts.append(s3d.at(s3d.material(s3d.box(f"hook_{i}", 14, 14, 40), *CHROME),
                                x=140, z=250, rz=i * 22.5))
        # Long neck + headstock + 5 tuners
        parts.append(s3d.at(s3d.material(s3d.box("neck", 46, 26, 620), *WALNUT), y=100, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("headstock", 90, 26, 140), *WALNUT), y=100, z=840))
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.box(f"tuner_{i}", 24, 20, 20), *CHROME),
                                x=-56 if i % 2 == 0 else 56, y=100, z=860 + i * 24))
    return s3d.assembly("hobby_banjo_5string_resonator", *parts)
