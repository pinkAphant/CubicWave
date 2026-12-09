"""Four-skull totem sculpted black pillar candle with recessed flame."""
import sand3d as s3d

WIDTH = 110
DEPTH = 110
HEIGHT = 290

BLACK_WAX = ("ceramic", "#181A1E")
BONE_WAX = ("ceramic", "#E5E0D5")
FLAME_MAT = ("light", "#FFB84D")


def build():
    parts = []
    with s3d.facets(8):
        # Base skull wax block (z=0..110)
        base_skull = s3d.at(
            s3d.material(s3d.box("base_skull_wax", 104, 104, 110), *BLACK_WAX),
            z=0,
        )
        # Second skull wax block (z=110..210)
        mid_skull = s3d.at(
            s3d.material(s3d.box("mid_skull_wax", 96, 96, 100), *BONE_WAX),
            z=110,
        )
        # Top skull wax block (z=210..276)
        top_skull = s3d.at(
            s3d.material(s3d.box("top_skull_wax", 88, 88, 66), *BLACK_WAX),
            z=210,
        )
        parts.extend([base_skull, mid_skull, top_skull])

        # Carved eye sockets on base skull front (-Y)
        for side, sx in [("left", -22), ("right", 22)]:
            socket = s3d.at(
                s3d.material(s3d.box(f"eye_socket_{side}", 22, 16, 22), *BONE_WAX),
                x=sx,
                y=-48,
                z=62,
            )
            parts.append(socket)

        # Glowing flame seated in recessed top (z=276..290)
        flame = s3d.at(
            s3d.material(s3d.cone("candle_flame", 24, 14, d2=4), *FLAME_MAT),
            z=276,
        )
        parts.append(flame)

    return s3d.assembly("hallow_skull_stack_candle_pillar", *parts)
