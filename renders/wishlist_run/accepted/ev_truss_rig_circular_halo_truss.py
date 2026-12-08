"""Stylized low-poly circular halo truss rig with 6 radial spotlights (2400x2400x2950 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#2A2E34")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1080, 1080):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"upright_{sx}", 90, 2800), *ALU), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_{sx}", 240, 40), *STEEL), x=sx, z=0))
        # Horizontal circular truss ring at z=2800..2950
        parts.append(s3d.at(s3d.material(s3d.tube("halo_ring", 2200, 2040, 150), *ALU), z=2800))
        # 6 radial spotlights hanging under the ring
        for i in range(6):
            import math
            ang = math.radians(i * 60)
            lx = int(round(960 * math.cos(ang)))
            ly = int(round(960 * math.sin(ang)))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spot_{i}", 140, 180), *STEEL), x=lx, y=ly, z=2620))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_{i}", 120, 20), *LAMP), x=lx, y=ly, z=2600))
    return s3d.assembly("ev_truss_rig_circular_halo_truss", *parts)
