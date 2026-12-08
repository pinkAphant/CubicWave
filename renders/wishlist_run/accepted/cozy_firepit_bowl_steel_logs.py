"""Heavy blackened-steel patio firepit bowl on tripod ring with stacked logs and embers."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
BARK = ("bark", "#5A3820")
EMBER = ("light", "#FF5A1A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 42, 42, 220), *STEEL), x=0, y=260, z=0, rx=-18, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.tube("ring_stand", 560, 480, 120), *STEEL), z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("firepit_bowl", 420, 220, d2=760), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ember_bed", 620, 40), *EMBER), z=400))
        for i, (lx, ly, ang) in enumerate(((-90, -40, 24), (80, 30, -28), (0, 90, 12))):
            parts.append(s3d.at(s3d.material(s3d.box(f"split_log_{i}", 260, 72, 72), *BARK), x=lx, y=ly, z=420, rz=ang))
    return s3d.assembly("cozy_firepit_bowl_steel_logs", *parts)
