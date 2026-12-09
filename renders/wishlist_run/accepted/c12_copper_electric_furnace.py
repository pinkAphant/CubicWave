"""Rust C12 copper skin electric furnace seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) industrial electric arc furnace with copper coils, control box, and viewing port."""
import sand3d as s3d

COPPER = ("copper", "#B87333")
OXIDE = ("painted_metal", "#3A8E7E")
STEEL = ("steel", "#343A40")
EMBER = ("light", "#FF6B1A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("furnace_base", 750, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_drum", 620, 780), *OXIDE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_band_1", 650, 40), *COPPER), z=320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_band_2", 650, 40), *COPPER), z=620))
        parts.append(s3d.at(s3d.material(s3d.cone("furnace_hood", 620, 400, d2=220), *COPPER), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 180, 320), *STEEL), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("viewing_port", 140, 60), *EMBER), y=-310, z=500, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("control_box", 220, 160, 320), *STEEL), x=380, z=240))
    return s3d.assembly("c12_copper_electric_furnace", *parts)
