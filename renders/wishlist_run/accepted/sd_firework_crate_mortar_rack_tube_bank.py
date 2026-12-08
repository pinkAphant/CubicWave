"""680x320x440 mm 10-shot firework mortar launch rack seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8F643E")
TUBE = ("plastic", "#24282E")
STRIPE = ("painted_metal", "#E6A822")


def build():
    parts = []
    # Oak framed wooden rack (680 x 320 x 440)
    for sx in (-320, 320):
        for sy in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 440), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 680, 320, 36), *OAK), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("mid_rail", 680, 320, 32), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 680, 320, 32), *OAK), z=408))

    # Two rows of five HDPE launch tubes with warning stripes
    with s3d.facets(10):
        for i in range(5):
            tx = -240 + i * 120
            for j, ty in enumerate((-75, 75)):
                parts.append(s3d.at(s3d.material(s3d.box(f"tube_{i}_{j}", 76, 76, 360), *TUBE), x=tx, y=ty, z=76))
                parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{i}_{j}", 82, 82, 24), *STRIPE), x=tx, y=ty, z=320))

    return s3d.assembly("sd_firework_crate_mortar_rack_tube_bank", *parts)
