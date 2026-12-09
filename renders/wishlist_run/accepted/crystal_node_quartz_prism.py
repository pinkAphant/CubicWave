"""Pure White Quartz Cluster 720x680x1080 mm seated at z=0: pale rock base sprouting nine clear-white hexagonal quartz prisms."""
import sand3d as s3d

ROCK = ("rock", "#9a968e")
QUARTZ = ("glass", "#eef6fc")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cone("rock_base", 720, 220, d2=420), *ROCK))
    # (x, y, base_z, width, height, tilt_deg)
    prisms = [
        (0, 0, 180, 180, 900, 0),
        (-180, -60, 140, 130, 620, -14),
        (180, -50, 140, 130, 660, 14),
        (-120, 150, 150, 120, 560, -10),
        (130, 140, 150, 120, 540, 10),
        (-260, 40, 120, 100, 420, -18),
        (260, 30, 120, 100, 440, 18),
        (-60, -200, 120, 110, 480, -8),
        (70, -190, 120, 110, 460, 8),
    ]
    for i, (x, y, z0, w, h, tilt) in enumerate(prisms):
        parts.append(s3d.at(s3d.material(s3d.extrude(f"quartz_prism_{i}", s3d.polygon(6, w), h), *QUARTZ),
                            x=x, y=y, z=z0, ry=tilt))
    return s3d.assembly("crystal_node_quartz_prism", *parts)
