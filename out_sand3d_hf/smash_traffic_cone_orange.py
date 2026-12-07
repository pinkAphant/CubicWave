"""smash_traffic_cone_orange — 380x380x720 mm highway orange traffic cone.

Heavy square black rubber weighted base pad (380x380x42, beveled edges), tapered 10-facet
glossy orange cone body (d=290..66, z=42..720), and two flush white reflective collar bands
at z=410..520 and z=560..630. Dynamic physics prop (4 kg).
"""
import sand3d as s3d

RUBBER = ("rubber", "#26262a")
ORANGE = ("glossy_plastic", "#e8610f")
WHITE = ("glossy_plastic", "#f4f4ee")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "cone_base",
    "mass_kg": {"cone_base": 4.0},
    "root_extras": {"propRole": "smash_traffic_cone", "socketType": "prop", "contactDots": []},
}


def build():
    base = s3d.chamfer(s3d.box("cone_base", 380, 380, 42), 8)
    parts = [s3d.material(s3d.at(base, z=0), *RUBBER)]
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.cone("cone_body", 290, 678, d2=66), z=42), *ORANGE))
        parts.append(s3d.material(s3d.at(s3d.cone("collar_low", 176, 110, d2=140), z=410), *WHITE))
        parts.append(s3d.material(s3d.at(s3d.cone("collar_high", 124, 70, d2=102), z=560), *WHITE))
    return s3d.assembly("smash_traffic_cone_orange", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_traffic_cone_orange.glb")
