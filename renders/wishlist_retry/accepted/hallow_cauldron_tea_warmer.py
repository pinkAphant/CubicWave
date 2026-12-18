import sand3d as s3d

STEEL = ("steel", "#1e2226")
CERAMIC = ("ceramic", "#27272a")
FLAME = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 155, 12), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_column", 18, 190), *STEEL), x=58, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hook_arm", 12, 68), *STEEL), x=58, z=202, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("suspension_chain", 10, 50), *STEEL), z=172))
        parts.append(s3d.at(s3d.material(s3d.cone("mini_cauldron", 68, 72, d2=112), *CERAMIC), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tealight_cup", 42, 12), *STEEL), z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("tea_light_flame", 18, 28, d2=0), *FLAME), z=24))
    return s3d.assembly("hallow_cauldron_tea_warmer", *parts)
