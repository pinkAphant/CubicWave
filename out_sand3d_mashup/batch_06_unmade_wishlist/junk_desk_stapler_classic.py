"""Classic office stapler with rubber base, steel anvil, and hinged arm (165x42x62 mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#C4CAD0")
BODY = ("painted_metal", "#B82222")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("stapler_base", 162, 40, 14), *RUBBER), 3),
        s3d.at(s3d.material(s3d.box("anvil_plate", 24, 24, 4), *STEEL), x=-62, z=14),
        s3d.at(s3d.material(s3d.box("staple_rail", 136, 16, 18), *STEEL), x=4, z=16),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("stapler_arm", 156, 32, 24), *BODY), 4), z=34, ry=-6),
    ]
    return s3d.assembly("junk_desk_stapler_classic", *parts)
