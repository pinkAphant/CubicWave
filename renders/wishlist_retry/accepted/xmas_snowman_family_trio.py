"""Trio of snowmen carolers on a snowdrift (680x320x740 mm)."""
import sand3d as s3d

SNOW = ("snow", "#EEF4F7")
SNOW2 = ("snow", "#FAF7F2")
RED = ("velvet", "#C92A2A")
ORANGE = ("plastic", "#E87A24")
BOOK = ("fabric", "#FAF7F2")


def snowman(prefix, x, z0, d_bot, d_mid, d_head, scarf_h, with_book):
    parts = []
    with s3d.facets(8):
        bot = s3d.at(s3d.sphere(f"{prefix}_bottom", d_bot), x=x, z=z0)
        parts.append(s3d.material(bot, *SNOW))
        mid = s3d.at(s3d.sphere(f"{prefix}_middle", d_mid), x=x, z=z0 + d_bot - 20)
        parts.append(s3d.material(mid, *SNOW2))
        head = s3d.at(s3d.sphere(f"{prefix}_head", d_head), x=x, z=z0 + d_bot + d_mid - 30)
        parts.append(s3d.material(head, *SNOW2))
        nose = s3d.at(s3d.cone(f"{prefix}_carrot_nose", d_head // 4, d_head // 2),
                      x=x, y=-d_head // 2 + 10, z=z0 + d_bot + d_mid - 30 + d_head // 2, rx=90)
        parts.append(s3d.material(nose, *ORANGE))
        scarf = s3d.at(s3d.cylinder(f"{prefix}_scarf", d_mid - 10, scarf_h),
                       x=x, z=z0 + d_bot + d_mid - 30 - scarf_h // 2)
        parts.append(s3d.material(scarf, *RED))
    if with_book:
        book = s3d.at(s3d.box(f"{prefix}_songbook", 90, 20, 110), x=x, y=-d_mid // 2 + 10,
                      z=z0 + d_bot // 2)
        parts.append(s3d.material(book, *BOOK))
    return parts


def build():
    parts = []
    with s3d.facets(8):
        drift = s3d.at(s3d.cylinder("snowdrift", 680, 40), z=0)
        parts.append(s3d.material(drift, *SNOW))
    parts += snowman("tall", -200, 30, 220, 170, 120, 40, True)
    parts += snowman("medium", 0, 30, 190, 150, 110, 36, True)
    parts += snowman("baby", 200, 30, 150, 120, 90, 30, False)
    return s3d.assembly("xmas_snowman_family_trio", *parts)
