"""Deep-cycle RV/marine 12V battery with dual SAE posts and wingnut studs (315x175x235 mm)."""
import sand3d as s3d

CASE = ("plastic", "#222C38")
LID = ("plastic", "#1B222B")
BRASS = ("brass", "#C9A044")
LEAD = ("steel", "#8F959C")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("marine_case", 315, 175, 195), *CASE), 8))
    parts.append(s3d.at(s3d.material(s3d.box("marine_lid", 320, 180, 20), *LID), z=190))
    with s3d.facets(12):
        # Pair of SAE posts + threaded stainless/brass wingnut studs
        parts.append(s3d.at(s3d.material(s3d.cylinder("sae_pos", 20, 26), *LEAD), x=-115, y=-48, z=206))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stud_pos", 12, 28), *BRASS), x=-82, y=-48, z=206))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sae_neg", 18, 26), *LEAD), x=115, y=-48, z=206))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stud_neg", 12, 28), *BRASS), x=82, y=-48, z=206))
    # Wingnut ears on studs
    for sx in (-82, 82):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 34, 8, 12), *BRASS), x=sx, y=-48, z=218))
    # Flush recessed manifold caps
    parts.append(s3d.at(s3d.material(s3d.box("vent_strip_l", 95, 38, 10), *CASE), x=-60, y=34, z=208))
    parts.append(s3d.at(s3d.material(s3d.box("vent_strip_r", 95, 38, 10), *CASE), x=60, y=34, z=208))
    asm = s3d.assembly("car_battery_marine_deepcycle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
