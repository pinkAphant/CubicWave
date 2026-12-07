"""kit_cutting_board_bread — walnut paddle board with domed loaf and two slices."""
import sand3d as s3d

WALNUT = ("walnut", "#664125")
CRUST = ("foam", "#C98F49")


def build():
    parts = []
    board = s3d.at(s3d.box("paddle_board_main", 340, 200, 24), x=-58, z=0)
    parts.append(s3d.material(board, *WALNUT))
    grip = s3d.at(s3d.box("rounded_grip_handle", 96, 130, 24), x=160, z=0)
    hole_cutter = s3d.at(s3d.cylinder("hanging_hole_cutter", 26, 40), x=180)
    grip = s3d.cut(grip, hole_cutter)
    parts.append(s3d.material(grip, *WALNUT))
    with s3d.facets(8):
        loaf_base = s3d.at(s3d.cylinder("loaf_crust_base", 190, 26),
                           x=-70, z=24)
        parts.append(s3d.material(loaf_base, *CRUST))
        loaf = s3d.at(s3d.dome("domed_artisan_loaf", 180, 84), x=-70, z=40)
        parts.append(s3d.material(loaf, *CRUST))
        for i, (sy, tilt) in enumerate(((42, 20), (-42, -20))):
            with s3d.facets(6):
                slice_ = s3d.at(s3d.cylinder(f"bread_slice_{i}", 118, 16),
                                x=45, y=sy, z=24)
            slice_ = s3d.at(slice_, ry=tilt)
            parts.append(s3d.material(slice_, *CRUST))
    return s3d.assembly("kit_cutting_board_bread", *parts)
