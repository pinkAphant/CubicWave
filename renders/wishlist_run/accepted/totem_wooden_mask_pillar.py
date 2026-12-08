"""Four-Mask Shaman Pillar 520x520x1980 mm seated at z=0: walnut square post mounting four directional painted tribal masks."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
RED = ("painted_metal", "#D84828")
BLUE = ("painted_metal", "#2888B8")
CREAM = ("painted_metal", "#E8DCC0")
DARK = ("painted_metal", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 520, 120), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post", 220, 1620), *WALNUT), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("crown_orb", 220), *RED), z=1740))

    for i, (mx, my, rz, mat) in enumerate(((0, -130, 0, RED), (0, 130, 180, BLUE), (-130, 0, -90, BLUE), (130, 0, 90, RED))):
        parts.append(s3d.at(s3d.material(s3d.box(f"mask_{i}", 220, 60, 280), *mat), x=mx, y=my, z=1360, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"eye_l_{i}", 44, 20, 44), *CREAM), x=mx - 52, y=my - 34 if rz == 0 else my + 34, z=1480, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"eye_r_{i}", 44, 20, 44), *CREAM), x=mx + 52, y=my - 34 if rz == 0 else my + 34, z=1480, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"mouth_{i}", 110, 20, 36), *DARK), x=mx, y=my - 34 if rz == 0 else my + 34, z=1400, rz=rz))

    return s3d.assembly("totem_wooden_mask_pillar", *parts)
