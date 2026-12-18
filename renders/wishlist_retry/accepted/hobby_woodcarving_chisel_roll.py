"""Unrolled canvas tool roll displaying six woodcarving gouges and a turned walnut mallet."""
import sand3d as s3d

FABRIC = ("fabric", "#8C7A5B")
OAK = ("oak", "#9C6B3B")
STEEL = ("steel", "#D0D6DC")
WALNUT = ("walnut", "#5A3820")

WIDTH = 340
DEPTH = 240
HEIGHT = 38


def build():
    parts = []
    # Canvas tool roll mat (340 x 240 x 12)
    mat = s3d.at(
        s3d.material(s3d.box("canvas_tool_roll_mat", WIDTH, DEPTH, 12), *FABRIC),
        z=0,
    )
    parts.append(mat)

    # Six woodcarving gouges (oak handles + steel blades)
    with s3d.facets(8):
        for i in range(6):
            cx = -125 + i * 50
            handle = s3d.at(
                s3d.material(s3d.cylinder(f"gouge_oak_handle_{i}", 20, 96), *OAK),
                x=cx,
                y=-48,
                z=12,
                rx=-90,
            )
            blade = s3d.at(
                s3d.material(s3d.box(f"gouge_steel_blade_{i}", 12, 64, 10), *STEEL),
                x=cx,
                y=32,
                z=12,
            )
            parts.extend([handle, blade])

        # Turned walnut carver's mallet (handle + head)
        mallet_handle = s3d.at(
            s3d.material(s3d.cylinder("carver_mallet_handle", 18, 150), *WALNUT),
            x=130,
            y=-70,
            z=12,
            rx=-90,
        )
        mallet_head = s3d.at(
            s3d.material(s3d.cylinder("carver_mallet_head", 44, 76), *WALNUT),
            x=92,
            y=80,
            z=34,
            ry=90,
        )
        parts.extend([mallet_handle, mallet_head])

    return s3d.assembly("hobby_woodcarving_chisel_roll", *parts)
