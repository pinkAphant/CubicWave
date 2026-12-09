"""Stylized low-poly tailgate beer-pong table with two 10-cup triangles."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
TOP = ("painted_metal", "#1E2228")
CUP = ("plastic", "#D82820")

W, D, H = 2400, 620, 720


def build():
    parts = []
    # Four folding aluminium legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-1080, -240), (1080, -240), (-1080, 240), (1080, 240))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tailgate_leg_{i}", 44, 680), *ALU), x=lx, y=ly, z=0))

    # Graphic top slab (2400 x 620 x 40 at z=680..720)
    parts.append(s3d.at(s3d.material(s3d.box("graphic_top", W, D, 40), *TOP), z=680))

    # Two 10-cup triangles of red party cups (5-3-2)
    with s3d.facets(8):
        for side, cx in (("left", -720), ("right", 720)):
            for i in range(5):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{side}_row0_{i}", 68, 90), *CUP), x=cx + (i - 2) * 76, y=-220, z=720))
            for i in range(3):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{side}_row1_{i}", 68, 90), *CUP), x=cx + (i - 1) * 76, y=-140, z=720))
            for i in range(2):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{side}_row2_{i}", 68, 90), *CUP), x=cx + (i - 0.5) * 76, y=-60, z=720))

    return s3d.assembly("ev_tailgate_games_beer_pong_table", *parts)
