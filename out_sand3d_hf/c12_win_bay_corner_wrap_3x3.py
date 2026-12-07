"""Mid-century L-shaped panoramic glazing with a top-hinged lower awning vent."""
import sand3d as s3d

W, D, H = 3000, 3000, 3000
CONCRETE = ("concrete", "#aaa9a1")
ALU = ("aluminium", "#2d3238")
GLASS = ("glass", "#a0d2ee")


def build():
    parts = []
    parts.append(s3d.material(s3d.at(s3d.box("corner_concrete_plinth_y", 3000, 200, 500), y=-1400, z=0), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("corner_concrete_plinth_x", 200, 2800, 500), x=-1400, y=100, z=0), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("corner_concrete_lintel_y", 3000, 200, 550), y=-1400, z=2450), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("corner_concrete_lintel_x", 200, 2800, 550), x=-1400, y=100, z=2450), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("corner_far_pier_y", 160, 200, 1950), x=1420, y=-1400, z=500), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("corner_far_pier_x", 200, 160, 1950), x=-1400, y=1420, z=500), *CONCRETE))
    post = s3d.material(s3d.at(s3d.box("corner_slender_post", 80, 80, 1950), x=-1400, y=-1400, z=500), *ALU)
    parts.append(post)
    for x in (1320,):
        parts.append(s3d.material(s3d.at(s3d.box("corner_end_mullion_y", 40, 40, 1950), x=x, y=-1390, z=500), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("corner_end_mullion_x", 60, 40, 1950), x=-1400, y=1320, z=500), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("corner_fixed_panorama_y", 2620, 16, 1200), x=-10, y=-1400, z=1250), *GLASS, opacity=0.43))
    parts.append(s3d.material(s3d.at(s3d.box("corner_fixed_panorama_x", 16, 2620, 1200), x=-1400, y=-10, z=1250), *GLASS, opacity=0.43))
    parts.append(s3d.material(s3d.at(s3d.box("corner_fixed_lower_x", 16, 2620, 450), x=-1400, y=-10, z=750), *GLASS, opacity=0.43))
    transom = s3d.material(s3d.at(s3d.box("corner_awning_transom", 2620, 60, 50), x=-10, y=-1400, z=1200), *ALU)
    parts.append(transom)
    sash_parts = []
    sash_frame = []
    for z in (750, 1160):
        sash_frame.append(s3d.at(s3d.box("corner_awning_rail", 2620, 40, 40), x=-10, y=-1440, z=z))
    for x in (-1300, 1280):
        sash_frame.append(s3d.at(s3d.box("corner_awning_stile", 40, 32, 410), x=x, y=-1436, z=790))
    sash_parts.append(s3d.material(s3d.join(*sash_frame), *ALU))
    sash_parts.append(s3d.material(s3d.at(s3d.box("corner_awning_pane", 2540, 12, 370), x=-10, y=-1428, z=790), *GLASS, opacity=0.43))
    awning_sash = s3d.group("corner_awning_vent", *sash_parts)
    s3d.joint("corner_awning_hinge", awning_sash, on=s3d.bbox(transom, "-Y+Z"), kind="revolute", axis="X", range=(0, 38))
    return s3d.assembly("c12_win_bay_corner_wrap_3x3", *parts, awning_sash)
