"""Opposing marble and patina-copper koi spiraling around a wave spire."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1100, 1100, 1920
MARBLE = ("marble", "#EEE5D3")
SHADE = ("marble", "#C9C8BE")
COPPER = ("copper", "#579B88")
WATER = ("water", "#3B9FC1")
CONCRETE = ("concrete", "#687473")


def koi(name, side, material):
    body = s3d.loft(f"{name}_curved_body",
                    s3d.at(s3d.ellipse(170, 190), x=side*250, y=70, z=760 if side == 1 else 764),
                    s3d.at(s3d.ellipse(300, 250), x=side*350, y=-30, z=980 if side == 1 else 984),
                    s3d.at(s3d.ellipse(330, 270), x=side*280, y=-160, z=1270 if side == 1 else 1274),
                    s3d.at(s3d.ellipse(260, 230), x=side*100, y=-120, z=1530 if side == 1 else 1534),
                    s3d.at(s3d.ellipse(210, 200), x=-side*90, y=10, z=1710 if side == 1 else 1714))
    head = s3d.at(s3d.sphere(f"{name}_blunt_head", 250), x=-side*110, y=-20, z=1650)
    tail_a = s3d.at(s3d.wedge(f"{name}_tail_fan_a", 230, 70, 220), x=side*265, y=80, z=690, ry=side*55)
    tail_b = s3d.transform(s3d.copy(tail_a), mirror="y")
    fin = s3d.at(s3d.wedge(f"{name}_swept_pectoral_fin", 250, 65, 220), x=side*280, y=-230, z=1210, ry=side*58)
    dorsal = s3d.at(s3d.wedge(f"{name}_dorsal_fin", 70, 180, 300), x=side*390, y=10, z=990, ry=side*20)
    eye = s3d.at(s3d.sphere(f"{name}_stone_eye", 48), x=-side*155, y=-120, z=1790)
    return [s3d.material(p, *material) for p in (body, head, tail_a, tail_b, fin, dorsal)] + [s3d.material(eye, *SHADE)]


def build():
    with s3d.facets(8):
        parts = [
            s3d.material(s3d.at(s3d.cylinder("octagonal_pedestal_foot", WIDTH, 170), z=0), *CONCRETE),
            s3d.material(s3d.at(s3d.cylinder("octagonal_marble_step", 960, 180), z=170), *SHADE),
            s3d.material(s3d.at(s3d.cylinder("octagonal_pedestal_drum", 760, 260), z=350), *MARBLE),
            s3d.material(s3d.at(s3d.cylinder("octagonal_pedestal_cap", 900, 70), z=610), *MARBLE),
        ]
        spire = s3d.loft("faceted_blue_water_spire",
                         s3d.at(s3d.polygon(7, 350), z=680),
                         s3d.at(s3d.polygon(7, 260), x=60, z=1010),
                         s3d.at(s3d.polygon(6, 190), x=-45, z=1390),
                         s3d.at(s3d.polygon(5, 90), z=1750))
        crest = s3d.at(s3d.cone("water_spire_crest", 120, 170, d2=20), z=1750)
        parts += [s3d.material(spire, *WATER), s3d.material(crest, *WATER)]
        parts += koi("cream_marble_koi", 1, MARBLE)
        parts += koi("patina_copper_koi", -1, COPPER)
    return s3d.assembly("statue_koi_twin_pedestal", *parts)
