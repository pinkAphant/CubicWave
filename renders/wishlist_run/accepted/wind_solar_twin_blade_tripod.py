"""Collapsible tripod tactical wind generator with 2-blade propeller."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
ALU = ("aluminium", "#969CA2")
BLADE = ("plastic", "#24262A")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -560), (-485, 280), (485, 280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 42, 1280), *OLIVE), x=lx, y=ly, z=20))
            parts.append(s3d.at(s3d.material(s3d.cone(f"ground_stake_{i}", 24, 120, d2=8), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub", 180, 220), *ALU), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle_pod", 140, 320), *ALU), y=60, z=1380, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("rear_fin", 24, 260, 220), *OLIVE), y=280, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box("blade_1", 1300, 24, 110), *BLADE), y=-120, z=1380))
        parts.append(s3d.at(s3d.material(s3d.box("blade_2", 110, 24, 1300), *BLADE), y=-120, z=1050))
    return s3d.assembly("wind_solar_twin_blade_tripod", *parts)
