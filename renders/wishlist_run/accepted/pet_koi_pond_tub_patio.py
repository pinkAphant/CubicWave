"""Above-ground cedar-clad patio koi tub with lily pads and bamboo spout (980x980x380mm)."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
WATER = ("water", "#38A3A5")
LEAF = ("leaf", "#248A3E")
PINK = ("painted_metal", "#E874A8")
BAMBOO = ("pine", "#C6935A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("tub_base", 980, 240), *OAK))
        parts.append(s3d.at(s3d.material(s3d.torus("tub_rim", 940, 48), *OAK), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pond_water", 900, 20), *WATER), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lily_pad_1", 180, 14), *LEAF), x=-180, y=120, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lily_pad_2", 150, 14), *LEAF), x=160, y=-140, z=240))
        parts.append(s3d.at(s3d.material(s3d.sphere("lotus_bud", 60), *PINK), x=-180, y=120, z=254))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_post", 48, 340), *BAMBOO), x=340, y=220, z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_arm", 40, 260), *BAMBOO), x=340, y=220, z=540, rx=90))
    return s3d.assembly("pet_koi_pond_tub_patio", *parts)
