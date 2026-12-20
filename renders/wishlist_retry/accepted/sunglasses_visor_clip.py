"""Padded leather car-visor magnetic sunglasses clip with chrome spring clamp."""
import sand3d as s3d

LEATHER = ("leather", "#2C3038")
CHROME = ("chrome", "#D4DAE0")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Leather padded clip body seated at z=0 (42 x 24 x 28)
    body = s3d.at(s3d.material(s3d.box("leather_clip_body", 42, 24, 28), *LEATHER), z=0)
    parts.append(body)

    # Chrome spring clamp jaw (42 x 28 x 8 at z=28)
    clamp = s3d.at(s3d.material(s3d.box("chrome_spring_clamp", 42, 28, 8), *CHROME), z=28)
    parts.append(clamp)

    # Soft rubber magnetic sunglasses pad (28 x 24 x 10 at z=36 -> total Z=46)
    pad = s3d.at(s3d.material(s3d.box("magnetic_sunglasses_pad", 28, 24, 10), *RUBBER), z=36)
    parts.append(pad)

    return s3d.assembly("sunglasses_visor_clip", *parts)
