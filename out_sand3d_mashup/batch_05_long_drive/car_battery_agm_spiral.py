"""AGM 6-cylinder spiral-cell off-road battery with red top cover (255x172x205 mm)."""
import sand3d as s3d

DARK_GREY = ("plastic", "#2E3136")
RED_TOP = ("plastic", "#BD2622")
LEAD = ("steel", "#959BA2")


def build():
    parts = []
    # Base skirt plate
    parts.append(s3d.material(s3d.box("base_plate", 255, 172, 18), *DARK_GREY))
    # 6 spiral-cell cylinders in 2x3 cluster
    with s3d.facets(16):
        for cx in (-82, 0, 82):
            for cy in (-42, 42):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cell_{cx}_{cy}", 80, 165), *DARK_GREY), x=cx, y=cy, z=14))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{cx}_{cy}", 82, 22), *RED_TOP), x=cx, y=cy, z=172))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pos_post", 20, 26), *LEAD), x=-82, y=-42, z=184))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neg_post", 18, 26), *LEAD), x=82, y=-42, z=184))
    parts.append(s3d.at(s3d.material(s3d.box("top_bridge", 180, 92, 16), *RED_TOP), z=176))
    asm = s3d.assembly("car_battery_agm_spiral", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
