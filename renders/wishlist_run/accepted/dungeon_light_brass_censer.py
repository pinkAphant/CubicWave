"""Temple Brass Censer Stand 460x460x1480 mm seated at z=0: tripod `brass` (#d8a84e) shepherd's crook stand suspending a perforated spherical incense censer glowing `light` (#ffaa44) (`s3d.facets(10)`)."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
EMBER = ("light", "#FFAA44")


def build():
    parts = []
    with s3d.facets(10):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 26, 1020), *BRASS), x=0, y=180, z=0, rx=-10, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crook_shaft", 34, 1320), *BRASS), z=160))
        parts.append(s3d.at(s3d.material(s3d.torus("crook_hook", 220, 34), *BRASS), z=1260))
        parts.append(s3d.at(s3d.material(s3d.sphere("censer", 240), *BRASS), z=620))
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_core", 150), *EMBER), z=665))
    return s3d.assembly("dungeon_light_brass_censer", *parts)
