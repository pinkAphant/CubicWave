"""Gavle-style braided straw Yule goat seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#D6B262")
SCARLET = ("fabric", "#D62424")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_leg_{sx}", 64, 320), *OAK), x=sx * 110, y=-180, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rear_leg_{sx}", 64, 320), *OAK), x=sx * 110, y=180, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("straw_body", 420), *OAK), y=40, z=280))
        parts.append(s3d.at(s3d.material(s3d.sphere("goat_head", 220), *OAK), y=-220, z=620))
        parts.append(s3d.at(s3d.material(s3d.torus("horn_l", 160, 28), *OAK), x=-110, y=-220, z=760, ry=25))
        parts.append(s3d.at(s3d.material(s3d.torus("horn_r", 160, 28), *OAK), x=110, y=-220, z=760, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.torus("neck_ribbon", 240, 36), *SCARLET), y=-160, z=540))
    return s3d.assembly("wf_euro_nordic_straw_goat", *parts)
