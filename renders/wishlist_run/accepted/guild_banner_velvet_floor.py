"""Velvet Guild Crest Floor Standard 680x440x2240 mm seated at z=0: brass footed pole with crossbar suspending a fringed crimson velvet banner bearing a gold shield crest."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
VELVET = ("velvet", "#981C28")
GOLD = ("brass", "#E8C058")

W, D, H = 680, 440, 2240


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("standard_base", 420, 60), *BRASS), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("standard_pole", 56, 2180), *BRASS), z=60)
        crossbar = s3d.at(s3d.material(s3d.cylinder("crossbar", 36, W), *BRASS),
                          x=-W // 2, y=-20, z=2100, ry=90)
        parts += [base, pole, crossbar]
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bar_end_{sx}", 60), *BRASS),
                                x=sx * (W // 2 - 30), y=-20, z=2070))
        finial = s3d.at(s3d.material(s3d.cone("spear_finial", 90, 160, d2=0), *GOLD), z=2080)
        parts.append(finial)

    cloth = s3d.at(s3d.material(s3d.box("velvet_banner", 560, 24, 1200), *VELVET),
                   y=-40, z=880)
    parts.append(cloth)
    for i in range(4):
        fringe = s3d.at(s3d.material(s3d.box(f"fringe_{i}", 120, 20, 90), *VELVET),
                        x=-210 + i * 140, y=-40, z=790)
        parts.append(fringe)
    crest = s3d.at(s3d.material(s3d.box("shield_crest", 220, 16, 260), *GOLD),
                   y=-56, z=1420)
    parts.append(crest)
    return s3d.assembly("guild_banner_velvet_floor", *parts)
