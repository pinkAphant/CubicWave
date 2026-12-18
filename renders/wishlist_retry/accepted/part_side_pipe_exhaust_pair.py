"""Twin chrome muscle-car side-pipe exhausts with perforated heat shields."""
import sand3d as s3d

CHROME = ("chrome", "#cfd6dc")
DARK = ("steel", "#282c30")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            # Mounting bracket connecting to the car body
            parts.append(s3d.at(s3d.material(s3d.box(f"exhaust_mount_{sx}", 24, 120, 180), *DARK), x=sx * 108, y=0, z=0))
            # Main collector tube
            parts.append(s3d.at(s3d.material(s3d.tube(f"exhaust_collector_{sx}", 84, 68, 1280), *CHROME), x=sx * 78, y=640, z=90, rx=90))
            # Perforated heat shield sleeve
            parts.append(s3d.at(s3d.material(s3d.tube(f"heat_shield_{sx}", 96, 86, 560), *DARK), x=sx * 78, y=420, z=90, rx=90))
            # Angled turn-out chrome tip
            parts.append(s3d.at(s3d.material(s3d.cone(f"exhaust_tip_{sx}", 84, 180, d2=68), *CHROME), x=sx * 78, y=-640, z=90, rx=90))
    return s3d.assembly("part_side_pipe_exhaust_pair", *parts)
