"""Wooden stage stand holding three heraldic fanfare trumpets seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
BRASS = ("brass", "#E2B644")
CRIMSON = ("fabric", "#9E1B30")
GOLD = ("fabric", "#E2B644")


def build():
    parts = []
    # Oak rack base and uprights (680 x 340 x 840)
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 680, 340, 48), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_l", 44, 44, 792), *OAK), x=-318, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_r", 44, 44, 792), *OAK), x=318, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 680, 44, 44), *OAK), z=796))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cradle", 620, 60, 44), *OAK), z=320))

    with s3d.facets(8):
        for i, tx in enumerate((-180, 0, 180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trumpet_tube_{i}", 34, 560), *BRASS), x=tx, z=220))
            parts.append(s3d.at(s3d.material(s3d.cone(f"trumpet_bell_{i}", 44, 110, d2=130), *BRASS), x=tx, z=120))
            parts.append(s3d.at(s3d.material(s3d.box(f"trumpet_banner_{i}", 90, 14, 260), *(CRIMSON if i == 1 else GOLD)), x=tx, y=-30, z=480))

    return s3d.assembly("wf_euro_brass_trumpet_rack", *parts)
