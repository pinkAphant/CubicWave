"""Metric 2200x1400x2350 mm striped canvas carnival ring-toss midway booth."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
BLUE = ("velvet", "#2563EB")
CREAM = ("velvet", "#FAF7F2")
EMERALD = ("glass", "#10B981")
GOLD = ("brass", "#D4AF37")
CORAL = ("velvet", "#F97316")


def build():
    parts = []
    # Oak timber-frame stall (2200 x 1400 x 2350)
    for sx in (-1060, 1060):
        for sy in (-660, 660):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 80, 80, 2270), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 2120, 40, 2170), *OAK), y=660, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("front_counter", 2120, 320, 60), *OAK), y=-620, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("counter_skirt", 2120, 40, 940), *OAK), y=-700, z=0))

    # 24 emerald glass bottles on front counter
    with s3d.facets(6):
        for i in range(24):
            bx = -920 + (i % 12) * 165
            by = -620 if i < 12 else -520
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{i}", 56, 180), *EMERALD), x=bx, y=by, z=1000))

    # Striped blue & cream canvas canopy (z=2070..2350)
    for i in range(8):
        stripe_mat = BLUE if i % 2 == 0 else CREAM
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_stripe_{i}", 275, 1400, 280), *stripe_mat), x=-962 + i * 275, z=2070))

    # Hanging plush prizes
    with s3d.facets(6):
        for i, px in enumerate((-600, -200, 200, 600)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"plush_{i}", 140), *(CORAL if i % 2 == 0 else GOLD)), x=px, y=480, z=1680))

    return s3d.assembly("fest_ring_toss_game_booth", *parts)
