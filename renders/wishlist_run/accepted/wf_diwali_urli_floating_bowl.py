"""Hammered brass urli water bowl with floating diyas seated at z=0."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
WATER = ("water", "#5BB8D4")
MARIGOLD = ("light", "#FF9A28")
FLAME = ("light", "#FFE45E")


def build():
    with s3d.facets(12):
        # Wide-rimmed hammered brass basin (hollowed via s3d.cut)
        outer = s3d.at(s3d.cone("urli_outer", 320, 150, d2=520), z=0)
        inner = s3d.at(s3d.cone("urli_inner", 260, 130, d2=460), z=24)
        basin = s3d.at(s3d.material(s3d.cut(outer, inner), *BRASS), z=0)

        # Water surface inside basin
        water = s3d.at(s3d.material(s3d.cylinder("urli_water", 440, 24), *WATER), z=110)

    parts = [basin, water]

    # 5 floating tealight diyas (3 on inner ring, 2 on outer ring)
    with s3d.facets(6):
        for i in range(5):
            if i < 3:
                ang = math.radians(i * 120)
                dx, dy = int(round(110 * math.cos(ang))), int(round(110 * math.sin(ang)))
            else:
                ang = math.radians((i - 3) * 180)
                dx, dy = int(round(185 * math.cos(ang))), int(round(185 * math.sin(ang)))
            diya = s3d.at(s3d.material(s3d.cylinder(f"floating_diya_{i}", 64, 24), *BRASS), x=dx, y=dy, z=134)
            flame = s3d.at(s3d.material(s3d.cone(f"diya_flame_{i}", 24, 22, d2=4), *FLAME), x=dx, y=dy, z=158)
            parts.extend([diya, flame])

    # Marigold blooms floating on water
    with s3d.facets(6):
        for i in range(3):
            ang = math.radians(60 + i * 120)
            mx = int(round(155 * math.cos(ang)))
            my = int(round(155 * math.sin(ang)))
            bloom = s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 48), *MARIGOLD), x=mx, y=my, z=132)
            parts.append(bloom)

    return s3d.assembly("wf_diwali_urli_floating_bowl", *parts)
