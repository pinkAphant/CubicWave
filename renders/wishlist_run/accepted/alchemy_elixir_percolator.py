"""Arcane Elixir Percolator 520x440x880 mm seated at z=0: three-tier brass frame supporting stacked glass bulbs with glowing mana liquid and rubber stopper hoses."""
import sand3d as s3d

BRASS = ("brass", "#D4A448")
GLASS = ("glass", "#D8F4FF")
MANA = ("light", "#48E8FF")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(10):
        # Three-tier brass frame: base plate, 3 corner posts, mid shelf, top cap
        parts.append(s3d.material(s3d.box("base_plate", 520, 440, 24), *BRASS))
        for i, (x, y) in enumerate(((-230, -190), (230, -190), (-230, 190), (230, 190))):
            parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{i}", 24, 24, 856), *BRASS), x=x, y=y, z=24))
        parts.append(s3d.at(s3d.material(s3d.box("mid_shelf", 520, 440, 20), *BRASS), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("top_cap", 520, 440, 24), *BRASS), z=856))

        # Stacked glass bulbs with glowing mana liquid
        for i, (z0, d, h) in enumerate(((24, 220, 200), (440, 180, 180), (640, 140, 160))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_glass_{i}", d), *GLASS), z=z0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mana_liquid_{i}", int(d * 0.8)), *MANA), z=z0 + 10))

        # Rubber stopper hoses connecting the tiers
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_1", 40, 220), *RUBBER), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_2", 40, 200), *RUBBER), z=616))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stopper_top", 60, 60), *RUBBER), z=796))
    return s3d.assembly("alchemy_elixir_percolator", *parts)
