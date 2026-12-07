"""litter_glass_bottle_green — 76x76x240 mm upright faceted emerald glass bottle.

Faceted glass cylindrical body (d=76, z=0..135), tapered shoulder cone (d=76..28,
z=135..185), slender neck (d=28, z=185..224), flanged brass lip ring (z=224..240), and a
cream ceramic wrap label band at z=45..110. Smashable dynamic prop (0.5 kg).
Materials: glass, ceramic, brass.
"""
import sand3d as s3d

GLASS = ("glass", "#1f7a3a")
LABEL = ("ceramic", "#efe6cc")
BRASS = ("brass", "#c8a44a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bottle_body",
    "mass_kg": {"bottle_body": 0.5},
    "root_extras": {"propRole": "litter_bottle_green", "socketType": "prop",
                    "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.cylinder("bottle_body", 76, 135)
        parts.append(s3d.material(s3d.at(body, z=0), *GLASS))
        neck = s3d.cylinder("bottle_neck", 28, 39)
        parts.append(s3d.material(s3d.at(neck, z=185), *GLASS))
    with s3d.facets(6):
        shoulder = s3d.cone("bottle_shoulder", 76, 50, d2=28)
        parts.append(s3d.material(s3d.at(shoulder, z=135), *GLASS))
        lip = s3d.cylinder("bottle_lip_ring", 36, 16)
        parts.append(s3d.material(s3d.at(lip, z=224), *BRASS))
        label = s3d.cylinder("bottle_label_band", 78, 65)
        parts.append(s3d.material(s3d.at(label, z=45), *LABEL))
    return s3d.assembly("litter_glass_bottle_green", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_glass_bottle_green.glb")
