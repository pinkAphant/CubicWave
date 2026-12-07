"""C12 3000x250x1200 mm rambler crawlspace perimeter stem wall seated at z=0.

Concrete masonry stem with 250x120 mm projecting base footing lip, a recessed
420x220 mm foundation vent opening at z=760 mm fitted with angled aluminium
louver blades, and top pine mudsill plate.
"""
import sand3d as s3d

W, T, H = 3000, 250, 1200
CONCRETE = ("concrete", "#848582")
ALUMINIUM = ("aluminium", "#aeb5bc")
PINE = ("pine", "#c89d66")


def build():
    wall = s3d.material(s3d.box("crawlspace_wall", W, T, H - 220), *CONCRETE)
    wall = s3d.cut(
        wall,
        s3d.at(s3d.box("footing_cut", W, 320, 320), y=0, z=0),
        s3d.at(s3d.box("vent_cut", 420, 260, 260), x=0, y=0, z=760),
    )
    wall = s3d.at(wall, y=0, z=0)
    louver = s3d.material(
        s3d.at(s3d.box("vent_louvers", 420, 220, 220), x=0, y=0, z=760),
        *ALUMINIUM,
    )
    s3d.chamfer(louver, 4, "top side")
    louver = s3d.at(louver, rx=-28, anchor="center")
    mudsill = s3d.material(
        s3d.at(s3d.box("mudsill", W, 230, 220), y=-10, z=H - 220),
        *PINE,
    )
    return s3d.assembly("c12_rambler_crawlspace_wall_3x1200", wall, louver, mudsill)
