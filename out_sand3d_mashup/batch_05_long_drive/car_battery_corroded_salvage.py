"""Weathered salvage 12V battery with white-green sulfation crust on terminals and missing cap (255x172x220 mm)."""
import sand3d as s3d

FADED_BLK = ("plastic", "#363532")
ACID_CRUST = ("foam", "#B9C9B2")
LEAD = ("steel", "#70757A")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("case", 255, 172, 188), *FADED_BLK), 6))
    with s3d.facets(10):
        # 5 cell caps present, 1 missing leaving open hole
        for cx in (-90, -54, -18, 54, 90):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{cx}", 22, 12), *FADED_BLK), x=cx, y=24, z=186))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_l", 18, 24), *LEAD), x=-92, y=-52, z=186))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_r", 18, 24), *LEAD), x=92, y=-52, z=186))
        # Acid corrosion crust blobs around terminals
        parts.append(s3d.at(s3d.material(s3d.sphere("crust_1", 38), *ACID_CRUST), x=-92, y=-52, z=178))
        parts.append(s3d.at(s3d.material(s3d.sphere("crust_2", 26), *ACID_CRUST), x=-78, y=-44, z=182))
        parts.append(s3d.at(s3d.material(s3d.sphere("crust_3", 30), *ACID_CRUST), x=92, y=-52, z=180))
    asm = s3d.assembly("car_battery_corroded_salvage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
