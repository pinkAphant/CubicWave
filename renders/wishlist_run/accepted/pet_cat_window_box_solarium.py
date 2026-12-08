"""Clear acrylic cat window solarium box with side entry hole: 620x340x420 mm."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
PINE = ("pine", "#c6935a")
FABRIC = ("fabric", "#d9d2c5")


def build():
    parts = []
    # Pine mounting frame rails along the window sill
    for sx in (-290, 290):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{sx}", 40, 40, 420), *PINE), x=sx, y=150, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 620, 40, 40), *PINE), y=150, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bot", 620, 40, 40), *PINE), y=150, z=0))
    # 3-sided clear acrylic bay box (open front)
    parts.append(s3d.at(s3d.material(s3d.box("bay_floor", 540, 280, 20), *GLASS), y=-10, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("bay_back", 540, 20, 340), *GLASS), y=120, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bay_roof", 540, 280, 20), *GLASS), y=-10, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("bay_side_l", 20, 280, 340), *GLASS), x=-260, y=-10, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bay_side_r", 20, 280, 340), *GLASS), x=260, y=-10, z=60))
    # Fabric cushion inside
    parts.append(s3d.at(s3d.material(s3d.box("cushion", 460, 220, 60), *FABRIC), y=-10, z=60))
    return s3d.assembly("pet_cat_window_box_solarium", *parts)
