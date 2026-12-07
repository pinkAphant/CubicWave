"""Low stack of 4 sun-bleached silver plastic 5-spoke sedan wheel covers (395x395x165 mm)."""
import sand3d as s3d

SILVER_PL = ("plastic", "#A8AEB4")
DARK_PL = ("plastic", "#36393E")


def build():
    parts = []
    with s3d.facets(22):
        for i in range(4):
            bz = i * 36
            parts.append(s3d.at(s3d.material(s3d.tube(f"rim_{i}", 390, 325, 36), *SILVER_PL), z=bz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{i}", 105, 34), *DARK_PL), z=bz))
            for ang in (0, 72, 144, 216, 288):
                parts.append(s3d.at(s3d.material(s3d.box(f"sp_{i}_{ang}", 135, 34, 18), *SILVER_PL), x=105, z=bz + 16, rz=ang))
    asm = s3d.assembly("hubcap_stack_plastic_5spoke", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
