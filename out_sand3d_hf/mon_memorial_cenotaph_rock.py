"""Dark-rock civic memorial cenotaph (2400x1400x3200 mm): two-tier concrete base,
stepped rock pedestal, chamfered monolithic stela with capstone, brass
eternal-flame bowl with amber flame, recessed brass honor roll plaque."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
ROCK = ("rock", "#3E4045")
BRASS = ("brass", "#C9963B")
FLAME = ("light", "#FFB347")

STELA_Z, STELA_H = 750, 2150


def build():
    base = s3d.at(s3d.box("paving_base", 2400, 1400, 200), z=0)
    base = s3d.material(base, *CONCRETE)
    tier = s3d.at(s3d.box("paving_tier", 2050, 1150, 150), z=200)
    tier = s3d.material(tier, *CONCRETE)

    pedestal = s3d.at(s3d.chamfer(s3d.box("rock_pedestal", 1800, 900, 400), 20), z=350)
    pedestal = s3d.material(pedestal, *ROCK)

    stela = s3d.at(s3d.chamfer(s3d.box("rock_stela", 1400, 520, STELA_H), 40), z=STELA_Z)
    # recessed honor-roll plaque pocket on the front (-Y) face
    stela = s3d.cut(stela, s3d.at(s3d.box("plaque_pocket", 720, 60, 520),
                                  x=0, y=-260, z=STELA_Z + 750))
    stela = s3d.material(stela, *ROCK)

    plaque = s3d.at(s3d.box("honor_roll_plaque", 680, 40, 480),
                    x=0, y=-244, z=STELA_Z + 770)
    plaque = s3d.material(plaque, *BRASS)

    capstone = s3d.at(s3d.chamfer(s3d.box("capstone", 1520, 640, 140), 16), z=2900)
    capstone = s3d.material(capstone, *ROCK)

    with s3d.facets(12):
        bowl = s3d.cylinder("flame_bowl", 340, 80)
    bowl = s3d.at(bowl, z=3040)
    bowl = s3d.cut(bowl, s3d.at(s3d.cylinder("bowl_cavity", 260, 60), z=3060))
    bowl = s3d.material(bowl, *BRASS)

    with s3d.facets(8):
        flame = s3d.cone("eternal_flame", 160, 140, d2=40)
    flame = s3d.at(flame, z=3060)
    flame = s3d.material(flame, *FLAME)

    return s3d.assembly("mon_memorial_cenotaph_rock",
                        base, tier, pedestal, stela, plaque, capstone, bowl, flame)
