"""10x10 pop-up racing paddock canopy tent seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
FABRIC = ("fabric", "#2E5896")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1420, 1420):
            for sy in (-1420, 1420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 64, 2240), *ALU), x=sx, y=sy, z=0))
        # Scissor truss crossbars
        for sy in (-1420, 1420):
            parts.append(s3d.at(s3d.material(s3d.box(f"truss_x_{sy}", 2840, 40, 40), *ALU), y=sy, z=2180))
        for sx in (-1420, 1420):
            parts.append(s3d.at(s3d.material(s3d.box(f"truss_y_{sx}", 40, 2840, 40), *ALU), x=sx, z=2180))
        # Peaked fabric roof valance
        parts.append(s3d.at(s3d.material(s3d.box("roof_skirt", 3000, 3000, 160), *FABRIC), z=2220))
        parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 3000, 3000, 300), *FABRIC), z=2380))
    return s3d.assembly("pit_lane_canopy_paddock_tent", *parts)
