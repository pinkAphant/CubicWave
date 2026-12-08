"""Goblin Scrap-Door Shield 620x150x780 mm seated at z=0: mismatched pine planks, bent steel barrel hoops, jagged sawtooth edge."""
import sand3d as s3d

PINE = ("pine", "#8C643C")
STEEL = ("steel", "#525860")


def build():
    parts = []
    # 5 mismatched vertical pine planks (124 wide x 44 thick x 780 tall)
    for i in range(5):
        x = -248 + i * 124
        plank = s3d.at(s3d.box("shield_plank_%d" % i, 124, 44, 780), x=x, y=0, z=0)
        parts.append(s3d.material(plank, *PINE))
    # Jagged sawtooth steel edge trim along the top (z=740..780)
    for i in range(5):
        x = -248 + i * 124
        tooth = s3d.at(s3d.wedge("sawtooth_%d" % i, 124, 44, 40), x=x, y=0, z=740)
        parts.append(s3d.material(tooth, *STEEL))
    # Two bent steel barrel hoops across the front (y=-22..-44)
    for i, z in enumerate((180, 560)):
        hoop = s3d.at(s3d.box("barrel_hoop_%d" % i, 620, 22, 40), x=0, y=-33, z=z)
        parts.append(s3d.material(hoop, *STEEL))
    # Central steel boss (octagonal, 8 facets)
    boss = s3d.at(s3d.extrude("shield_boss", s3d.polygon(8, 180), 40), x=0, y=-22, z=390, rx=90)
    parts.append(s3d.material(boss, *STEEL))
    return s3d.assembly("rpg_shield_goblin_scrap", *parts)
