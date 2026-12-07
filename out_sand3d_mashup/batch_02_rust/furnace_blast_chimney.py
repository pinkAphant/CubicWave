"""Cylindrical blast-chimney steel furnace with slag tap spout 980x980x2240 mm."""
import sand3d as s3d

STEEL = ("steel", "#484D52")
RUST = ("painted_metal", "#7D422A")
EMBER = ("light", "#FF6A1E")
BAND = ("brushed_steel", "#687078")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_pad", 980, 160), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_vessel", 820, 760), *RUST), z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("taper_neck", 820, 420, d2=420), *STEEL), z=920))
        parts.append(s3d.at(s3d.material(s3d.tube("blast_flue", 420, 340, 900), *STEEL), z=1340))
        parts.append(s3d.at(s3d.material(s3d.torus("band_1", 840, 32), *BAND), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("slag_spout", 160, 260, 110), *BAND), y=-460, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("tap_glow", 110, 80, 60), *EMBER), y=-540, z=300))
    return s3d.assembly("furnace_blast_chimney", *parts)
