"""Rusted punched-tin jack-o'-lantern luminary with hinged back door."""
import sand3d as s3d

METAL = ("painted_metal", "#b45309")
DARK_METAL = ("painted_metal", "#7c3f12")
GLOW = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        # Ribbed sheet-metal pumpkin body (260 x 260 x 280 at z=0)
        for i in range(8):
            rib = s3d.at(
                s3d.material(s3d.cylinder(f"pumpkin_rib_{i}", 260, 280), *METAL),
                z=0,
            )
            parts.append(s3d.at(rib, rz=i * 45))

        # Hinged back door (flush on -Y face)
        door = s3d.at(s3d.material(s3d.box("back_door", 110, 12, 140), *DARK_METAL), y=-124, z=70)
        parts.append(door)

        # Top stem and arched bail handle reaching z=340
        stem = s3d.at(s3d.material(s3d.cylinder("pumpkin_stem", 36, 44), *DARK_METAL), z=280)
        parts.append(stem)
        for sx in (-100, 100):
            post = s3d.at(s3d.material(s3d.box(f"bail_post_{sx}", 16, 16, 40), *DARK_METAL), x=sx, z=280)
            parts.append(post)
        bail = s3d.at(s3d.material(s3d.box("bail_handle", 216, 16, 20), *DARK_METAL), z=320)
        parts.append(bail)

    with s3d.facets(6):
        inner_glow = s3d.at(s3d.material(s3d.sphere("inner_candle_glow", 140), *GLOW), z=70)
        parts.append(inner_glow)

    return s3d.assembly("hallow_pumpkin_lantern_metal", *parts)
