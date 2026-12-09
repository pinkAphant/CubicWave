"""Stone-ring propane fire pit with Adirondack chairs seated at z=0."""
import sand3d as s3d

STONE = ("concrete", "#71717a")
FLAME = ("light", "#ff9f1c")
EMBER = ("oak", "#5c3a21")
WOOD = ("oak", "#8b5a2b")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fire_ring_base", 1100, 220), *STONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("fire_ring_wall", 1100, 760, 260), *STONE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ember_bed", 740, 40), *EMBER), z=220))
        for i, (x, y, h) in enumerate(((-100, 0, 220), (0, 0, 260), (100, 0, 200))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 120, h, d2=20), *FLAME), x=x, y=y, z=260))
    for i, x in enumerate((-420, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"chair_seat_{i}", 260, 260, 40), *WOOD), x=x, z=340))
        parts.append(s3d.at(s3d.material(s3d.box(f"chair_back_{i}", 260, 40, 360), *WOOD), x=x, y=110, z=380))
        for j, (lx, ly) in enumerate(((-90, -90), (90, -90), (-90, 90), (90, 90))):
            parts.append(s3d.at(s3d.material(s3d.box(f"chair_leg_{i}_{j}", 30, 30, 340), *WOOD), x=x + lx, y=ly, z=0))
    return s3d.assembly("fest_fire_pit_lounge_ring", *parts)
