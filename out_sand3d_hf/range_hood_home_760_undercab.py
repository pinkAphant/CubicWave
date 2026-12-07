"""760mm low-profile wall-mount stainless range exhaust hood 760x500x160mm."""
import sand3d as s3d

W, D, H = 760, 500, 160
STEEL = ("brushed_steel", "#B8C0C6")
ALU = ("aluminium", "#9AA3AA")
DARK = ("plastic", "#3A4046")
LAMP = ("light", "#FFE8BA")

# side profile as (x=-z, y): sloped top from low beveled front (-Y) to tall wall back (+Y)
PROFILE = [(-14, -250), (-90, -250), (-160, 250), (-14, 250)]


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    canopy = s3d.extrude("trapezoid_canopy", s3d.poly(PROFILE), W)
    canopy = s3d.at(s3d.material(canopy, *STEEL), ry=90, x=-W / 2, z=0)
    p.append(canopy)
    # underside grease-filter grille bays + warm task lamps (mounted on the z=14 underside)
    for sx, tx in ((-1, "l"), (1, "r")):
        grille = _b(f"grease_filter_{tx}", 240, 320, 14, ALU, x=sx * 160, y=20, z=0)
        for i in range(5):
            grille = s3d.cut(grille, _b(
                f"filter_slot_{tx}_{i}", 200, 34, 18, ALU,
                x=sx * 160, y=-90 + i * 62, z=-2))
        p.append(grille)
        p.append(_b(f"task_lamp_{tx}", 100, 70, 14, LAMP, x=sx * 160, y=-190, z=0))
    # front fan/light rocker switches on a small trim plate (proud of the face)
    p.append(_b("switch_trim_plate", 150, 10, 50, STEEL, y=-240, z=22))
    p.append(_b("switch_fan_rocker", 34, 14, 22, DARK, x=-40, y=-245, z=26))
    p.append(_b("switch_light_rocker", 34, 14, 22, DARK, x=40, y=-245, z=26))
    return s3d.assembly("range_hood_home_760_undercab", *p)
