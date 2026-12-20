"""640x380x1280 mm dual racing-helmet air-dryer stand seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#282C30")
TUBE = ("aluminium", "#C4CCD2")
HELMET = ("glossy_plastic", "#C82824")
VISOR = ("glass", "#18242E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.box("dryer_base", 640, 380, 40), *ALU), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("dryer_column", 120, 120, 1060), *ALU), z=40))
        parts.append(s3d.at(s3d.material(s3d.box("dryer_crossbar", 640, 90, 50), *ALU), z=1040))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vent_tube_{sx}", 90, 220), *TUBE), x=sx * 220, z=1060, ry=sx * 25))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"helmet_{sx}", 280), *HELMET), x=sx * 220, z=1000))
    return s3d.assembly("pit_lane_helmet_dryer_rack", *parts)
