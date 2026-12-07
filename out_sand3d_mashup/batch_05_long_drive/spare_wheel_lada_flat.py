"""Classic Lada 13-inch radial spare tire on rusted 4-lug stamped steel rim lying flat (570x570x175 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#222426")
RIM_RUST = ("painted_metal", "#7A6A58")
LUG = ("steel", "#484C50")


def build():
    parts = []
    with s3d.facets(24):
        tire_outer = s3d.material(s3d.tube("tire_carcass", 570, 330, 175), *TIRE)
        parts.append(tire_outer)
        parts.append(s3d.at(s3d.material(s3d.torus("sidewall_bot", 450, 44), *TIRE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("sidewall_top", 450, 44), *TIRE), z=131))
        parts.append(s3d.at(s3d.material(s3d.tube("rim_barrel", 340, 308, 155), *RIM_RUST), z=10))
        # Stamped steel center dish with 4 lug bosses
        dish = s3d.at(s3d.material(s3d.cylinder("rim_dish", 316, 26), *RIM_RUST), z=120)
        bore = s3d.at(s3d.cylinder("center_bore", 62, 60), z=100)
        parts.append(s3d.cut(dish, bore))
        for ang in (0, 90, 180, 270):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lug_{ang}", 22, 18), *LUG), x=60, z=142, rz=ang))
    asm = s3d.assembly("spare_wheel_lada_flat", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
