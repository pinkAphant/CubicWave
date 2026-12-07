"""Faceted semicircular barrel tub accent chair 760x740x780 mm."""
import sand3d as s3d

BIRCH = ("birch", "#CCA87A")
FAB = ("fabric", "#D98E54")
FAB2 = ("fabric", "#E39B62")


def build():
    parts = []
    for i, (lx, ly) in enumerate(((-170, -170), (170, -170), (-170, 170), (170, 170))):
        with s3d.facets(8):
            leg = s3d.material(s3d.cylinder("slim_leg_%d" % i, 42, 200), *BIRCH)
        leg = s3d.at(leg, x=lx, y=ly, z=0)
        parts.append(leg)
    # U-shaped horseshoe shell as one joined solid: curved-look back panel + two arm horns
    back = s3d.material(s3d.box("shell_back", 760, 120, 560), *FAB)
    back = s3d.at(back, y=320, z=220)
    horn_l = s3d.material(s3d.box("shell_horn_l", 120, 600, 420), *FAB)
    horn_l = s3d.at(horn_l, x=-320, y=-60, z=220)
    horn_r = s3d.material(s3d.box("shell_horn_r", 120, 600, 420), *FAB)
    horn_r = s3d.at(horn_r, x=320, y=-60, z=220)
    shell = s3d.join(back, horn_l, horn_r)
    shell = s3d.chamfer(shell, 45)
    parts.append(shell)
    # Solid seat deck overlapping the shell walls + plump cushion
    with s3d.facets(12):
        deck = s3d.material(s3d.cylinder("seat_deck", 620, 250), *FAB)
    deck = s3d.at(deck, z=180)
    parts.append(deck)
    with s3d.facets(12):
        cushion = s3d.material(s3d.cylinder("seat_cushion", 540, 91), *FAB2)
    cushion = s3d.at(cushion, z=420)
    parts.append(cushion)
    return s3d.assembly("armchair_barrel_tub", *parts)
