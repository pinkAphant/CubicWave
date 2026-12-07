"""Double-row stacked rubber truck tire barricade filled with compacted earth 1960x920x1160 mm."""
import sand3d as s3d

TIRE = ("rubber", "#242629")
DIRT = ("soil", "#5E4B38")
WOOD = ("pine", "#9C7448")


def build():
    parts = []
    with s3d.facets(12):
        for tx in (-660, 0, 660):
            for tz in (0, 280, 560, 840):
                parts.append(s3d.at(s3d.material(s3d.tube(f"tire_{tx}_{tz}", 640, 340, 270), *TIRE), x=tx, z=tz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dirt_{tx}", 360, 1080), *DIRT), x=tx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_plank", 1840, 420, 60), *WOOD), z=1100))
    return s3d.assembly("barricade_tire_stack", *parts)
