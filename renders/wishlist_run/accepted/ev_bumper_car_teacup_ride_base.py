"""Stylized low-poly bumper car (teacup ride base) seated at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#e8c028")
STEEL = ("steel", "#454b52")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    with s3d.facets(12):
        # Four rubber bumper tires at z=0
        for i, (tx, ty) in enumerate(((-420, -420), (420, -420), (-420, 420), (420, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_tire_%d" % i, 220, 160), *RUBBER), x=tx, y=ty, z=0))
        # Steel planetary gear plinth
        parts.append(s3d.at(s3d.material(s3d.cylinder("gear_plinth", 920, 180), *STEEL), z=120))
        # Yellow floral teacup tub (hollowed cylinder)
        tub_outer = s3d.at(s3d.cylinder("teacup_tub", 1120, 620), z=300)
        tub_cut = s3d.at(s3d.cylinder("teacup_cut", 960, 560), z=360)
        parts.append(s3d.at(s3d.material(s3d.cut(tub_outer, tub_cut), *YELLOW), z=0))
        # Side handle ring & center hand-wheel
        parts.append(s3d.at(s3d.material(s3d.torus("handle_ring", 420, 36), *CHROME), z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hand_wheel", 80, 320), *STEEL), z=600))
    asm = s3d.assembly("ev_bumper_car_teacup_ride_base", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
