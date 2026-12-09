"""Gold Nugget Vein Boulder 980x920x840 mm seated at z=0: warm quartz-flecked rock boulder studded with gleaming brass gold ore chunks."""
import sand3d as s3d

ROCK = ("rock", "#847C70")
GOLD = ("brass", "#F0C438")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("boulder_base", 980, 520, d2=620), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("boulder_crown", 640, 320), *ROCK), z=520))
    with s3d.facets(6):
        for i, (gx, gy, gz, gs) in enumerate(((-220, -180, 340, 150), (200, -200, 300, 140), (0, 220, 420, 160), (-140, 60, 620, 130), (180, 40, 580, 120))):
            parts.append(s3d.at(s3d.material(s3d.box(f"gold_vein_{i}", gs, gs, gs), *GOLD), x=gx, y=gy, z=gz, rz=i * 23))
    return s3d.assembly("crystal_node_gold_vein", *parts)
