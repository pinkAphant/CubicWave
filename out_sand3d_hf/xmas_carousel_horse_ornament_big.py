import sand3d as s3d

W, D, H = 220, 110, 280
GOLD = ("brass", "#d4a843")
PORCELAIN = ("ceramic", "#faf7f2")
RED = ("velvet", "#c92a2a")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_gilded_base", 110, 20), *GOLD), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vertical_brass_pole", 12, 260), *GOLD), z=20))
        body = s3d.loft("porcelain_horse_body", s3d.at(s3d.circle(52), x=-58, z=143), s3d.at(s3d.circle(72), x=0, z=143), s3d.at(s3d.circle(48), x=55, z=153))
        parts.append(s3d.material(body, *PORCELAIN))
        for x, y, dx, h in ((-43, -22, -18, 150), (-43, 22, 12, 150), (43, -22, 28, 150), (43, 22, 4, 150)):
            leg = s3d.loft("prancing_horse_leg", s3d.at(s3d.circle(16), x=x + dx, y=y, z=30), s3d.at(s3d.circle(22), x=x, y=y, z=30 + h))
            parts.append(s3d.material(leg, *PORCELAIN))
        neck = s3d.loft("arched_horse_neck", s3d.at(s3d.circle(48), x=45, z=150), s3d.at(s3d.circle(36), x=67, z=213), s3d.at(s3d.circle(28), x=82, z=232))
        parts.append(s3d.material(neck, *PORCELAIN))
        parts.append(s3d.at(s3d.material(s3d.sphere("porcelain_horse_head", 48), *PORCELAIN), x=85, z=211))
        parts.append(s3d.at(s3d.material(s3d.cone("horse_muzzle", 30, 42, d2=22), *PORCELAIN), x=80, z=210, ry=70))
        for y in (-13, 13):
            parts.append(s3d.at(s3d.material(s3d.cone("pointed_horse_ear", 16, 34, d2=4), *PORCELAIN), x=76, y=y, z=234))
        parts.append(s3d.at(s3d.material(s3d.cone("flowing_horse_tail", 30, 78, d2=8), *PORCELAIN), x=-26, z=126, ry=-62))
        parts.append(s3d.at(s3d.material(s3d.box("red_velvet_saddle", 62, 76, 18), *RED), x=-5, z=177))
    return s3d.assembly("xmas_carousel_horse_ornament_big", *parts)
