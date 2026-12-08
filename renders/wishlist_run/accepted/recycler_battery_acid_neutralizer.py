"""Battery-acid neutralization and lead-recovery tank cart."""
import sand3d as s3d

STEEL = ("steel", "#484C50")
YELLOW = ("plastic", "#D4A624")
PVC = ("plastic", "#DCDAD2")
LEAD = ("steel", "#686E74")

W, D, H = 980, 680, 1050


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-420, 420):
            for sy in (-270, 270):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 70, 40), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cart_frame", 980, 680, 60), *STEEL), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("wash_tank", 880, 580, 620), *YELLOW), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("baffle_1", 20, 540, 560), *YELLOW), x=-180, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("baffle_2", 20, 540, 560), *YELLOW), x=180, z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drain_manifold", 48, 620), *PVC), x=460, y=-280, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lead_basket", 260, 280), *LEAD), x=-280, y=0, z=720))
    return s3d.assembly("recycler_battery_acid_neutralizer", *parts)
