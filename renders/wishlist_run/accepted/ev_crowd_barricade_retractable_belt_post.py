"""ev_crowd_barricade_retractable_belt_post — 1600x360x960 mm retractable belt stanchion pair."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD4")
BELT = ("fabric", "#1E2228")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            base = s3d.at(s3d.material(s3d.cylinder(f"stanchion_base_{sx}", 360, 40), *STEEL), x=sx * 720, z=0)
            post = s3d.at(s3d.material(s3d.cylinder(f"stanchion_post_{sx}", 60, 920), *STEEL), x=sx * 720, z=40)
            cap = s3d.at(s3d.material(s3d.dome(f"stanchion_cap_{sx}", 70, 30), *STEEL), x=sx * 720, z=930)
            parts += [base, post, cap]
    belt = s3d.at(s3d.material(s3d.box("retractable_belt", 1440, 12, 50), *BELT), z=800)
    parts.append(belt)
    return s3d.assembly("ev_crowd_barricade_retractable_belt_post", *parts)
