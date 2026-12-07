"""Chunky saddle-leather club armchair 860x860x820 mm."""
import sand3d as s3d

OAK = ("oak", "#734E2E")
LEA = ("leather", "#7B4527")
LEA2 = ("leather", "#8C5130")


def build():
    parts = []
    for i, (lx, ly) in enumerate(((-380, -380), (380, -380), (-380, 380), (380, 380))):
        foot = s3d.material(s3d.box("oak_foot_%d" % i, 65, 65, 70), *OAK)
        foot = s3d.at(foot, x=lx, y=ly, z=0)
        parts.append(foot)
    base = s3d.material(s3d.box("leather_base_box", 840, 840, 230), *LEA)
    base = s3d.at(base, z=70)
    base = s3d.chamfer(base, 20)
    parts.append(base)
    for i, lx in enumerate((-350, 350)):
        arm = s3d.material(s3d.box("club_arm_%d" % i, 160, 860, 380), *LEA)
        arm = s3d.at(arm, x=lx, z=240)
        arm = s3d.chamfer(arm, 40)
        parts.append(arm)
    back = s3d.material(s3d.box("curved_back_bolster", 540, 180, 520), *LEA)
    back = s3d.at(back, y=330, z=300)
    back = s3d.chamfer(back, 70)
    parts.append(back)
    cushion = s3d.material(s3d.box("seat_cushion", 540, 620, 150), *LEA2)
    cushion = s3d.at(cushion, z=300)
    cushion = s3d.chamfer(cushion, 40)
    parts.append(cushion)
    return s3d.assembly("armchair_club_leather", *parts)
