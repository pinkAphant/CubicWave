"""Glazed white ceramic seated beckoning lucky-cat figurine (132x120x214 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F5F3EE")
CRIMSON = ("velvet", "#C6302B")
BRASS = ("brass", "#E2B544")
GOLD = ("glossy_plastic", "#E2B544")
BLACK = ("glossy_plastic", "#1E2024")
PINK = ("glossy_plastic", "#E89A94")


def build():
    parts = []
    with s3d.facets(8):
        cushion = s3d.at(s3d.cylinder("crimson_cushion_plinth", 118, 30), z=0)
        parts.append(s3d.material(cushion, *CRIMSON))
        body = s3d.at(s3d.sphere("plump_cat_body", 112), z=24)
        parts.append(s3d.material(body, *CERAMIC))
        tail = s3d.at(s3d.sphere("curled_tail", 30), y=-52, z=60)
        parts.append(s3d.material(tail, *CERAMIC))
        head = s3d.at(s3d.sphere("cat_head", 80), z=104)
        parts.append(s3d.material(head, *CERAMIC))
        for sx in (-1, 1):
            ear = s3d.at(s3d.wedge(f"pointed_ear_{sx}", 24, 20, 30), x=sx * 28, z=160)
            parts.append(s3d.material(ear, *CERAMIC))
            eye = s3d.at(s3d.sphere(f"eye_{sx}", 12), x=sx * 20, y=30, z=152)
            parts.append(s3d.material(eye, *BLACK))
        nose = s3d.at(s3d.sphere("nose", 10), y=34, z=141)
        parts.append(s3d.material(nose, *PINK))
        collar = s3d.at(s3d.torus("red_collar", 72, 10), z=108)
        parts.append(s3d.material(collar, *CRIMSON))
        bell = s3d.at(s3d.sphere("brass_bell", 22), y=50, z=102)
        parts.append(s3d.material(bell, *BRASS))
        # right paw holding gold coin
        r_paw = s3d.at(s3d.sphere("right_paw", 32), x=38, y=28, z=92)
        parts.append(s3d.material(r_paw, *CERAMIC))
        coin = s3d.at(s3d.cylinder("gold_coin", 26, 8), x=48, y=51, z=100, rx=90)
        parts.append(s3d.material(coin, *GOLD))
        # raised left beckoning paw on revolute hinge
        l_paw = s3d.at(s3d.sphere("beckoning_paw", 56), x=-34, y=6, z=158)
        l_forearm = s3d.at(s3d.cylinder("paw_forearm", 26, 50), x=-30, y=4, z=122, rz=18)
        paw_group = s3d.group("paw_group", s3d.material(l_paw, *CERAMIC), s3d.material(l_forearm, *CERAMIC))
        s3d.joint("paw_wave_hinge", paw_group, on=s3d.bbox(body, "-X-Z"),
                  kind="revolute", axis="X", range=(-22, 22))
        parts.append(paw_group)
    return s3d.assembly("decor_figurine_lucky_cat", *parts)
