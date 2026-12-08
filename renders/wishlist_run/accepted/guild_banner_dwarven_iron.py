"""Dwarven Iron-Crest Standard 740x460x2180 mm seated at z=0: bolted steel anvil-base post topped with a heavy brass hammer emblem and slate banner."""
import sand3d as s3d

STEEL = ("steel", "#464C54")
BRASS = ("brass", "#D8A84E")
SLATE = ("fabric", "#344868")


def build():
    parts = []
    with s3d.facets(8):
        anvil = s3d.at(s3d.material(s3d.box("anvil_base", 460, 460, 120), *STEEL), z=0)
        post = s3d.at(s3d.material(s3d.cylinder("banner_post", 64, 2060), *STEEL), z=120)
        crossbar = s3d.at(s3d.material(s3d.cylinder("banner_crossbar", 44, 740), *STEEL), x=-370, z=2130, ry=90)
        parts += [anvil, post, crossbar]
        for i, bx in enumerate((-180, 180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"base_bolt_{i}", 40, 30), *BRASS), x=bx, z=120))
        cloth = s3d.at(s3d.material(s3d.box("slate_banner", 620, 24, 1240), *SLATE), z=890)
        parts.append(cloth)
        # brass hammer emblem mounted on the banner face
        hammer_head = s3d.at(s3d.material(s3d.box("hammer_head", 220, 40, 110), *BRASS), y=-32, z=1560)
        hammer_shaft = s3d.at(s3d.material(s3d.box("hammer_shaft", 44, 30, 320), *BRASS), y=-25, z=1250)
        parts += [hammer_head, hammer_shaft]
    return s3d.assembly("guild_banner_dwarven_iron", *parts)
