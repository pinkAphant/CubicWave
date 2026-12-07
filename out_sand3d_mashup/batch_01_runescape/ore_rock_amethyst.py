"""Mining Guild amethyst geode rock with glowing purple crystals (1000x940x920mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#534D59')
ORE_MAT = ('glass', '#9E52D6')
SUB_MAT = ('light', '#C875FF')


def build():
    parts = []
    with s3d.facets(7):
        shell_raw = s3d.cone("geode_shell", 1000, 840, 480)
        cavity = s3d.at(s3d.sphere("geode_cavity", 540), y=-240, z=280)
        parts.append(s3d.material(s3d.cut(shell_raw, cavity), *ROCK_MAT))
        for i, (cx, cy, cz, rx, ry) in enumerate(((-90, -210, 320, -28, -14), (0, -230, 360, -32, 0), (95, -205, 310, -26, 16), (-45, -190, 440, -18, -8), (50, -190, 430, -20, 10))):
            crys = s3d.at(s3d.cone("amethyst_crystal_%d" % i, 86, 210, 8), x=cx, y=cy, z=cz, rx=rx, ry=ry)
            parts.append(s3d.material(crys, *ORE_MAT))
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate(((-190, -220, 290, 140, 18, -22), (180, -200, 340, 150, 14, 24), (20, -260, 210, 130, 26, 6), (-140, 190, 380, 135, -20, -16), (170, 170, 310, 125, -18, 20), (0, 20, 625, 145, 8, -10))):
        vein = s3d.at(s3d.chamfer(s3d.box("ore_vein_%d" % i, s, int(s * 0.78), int(s * 0.72)), 18), x=ox, y=oy, z=oz, rx=rx, ry=ry)
        parts.append(s3d.material(vein, *ORE_MAT))
    return s3d.assembly("ore_rock_amethyst", *parts)
