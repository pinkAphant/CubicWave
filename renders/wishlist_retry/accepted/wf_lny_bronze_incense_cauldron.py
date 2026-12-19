"""Three-legged temple bronze incense cauldron with glowing joss sticks."""
import sand3d as s3d

BRASS = ("brass", "#7A5C32")
ASH = ("soil", "#4A423C")
EMBER = ("light", "#FF7326")
STICK = ("oak", "#6E4222")


def build():
    parts = []
    with s3d.facets(12):
        # Three brass tripod legs seated at z=0
        for i, (lx, ly) in enumerate(((0, -220), (-190, 110), (190, 110))):
            leg = s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 48, 48, 220), *BRASS), x=lx, y=ly, z=0)
            parts.append(leg)

        # Hollowed 12-facet brass ding bowl (outer dia 680 mm)
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("ding_bowl_outer", 680, 320), *BRASS), z=200)
        bowl_cav = s3d.at(s3d.cylinder("ding_bowl_cav", 600, 280), z=260)
        bowl = s3d.cut(bowl_outer, bowl_cav)
        parts.append(bowl)

        # Twin upright loop handles reaching x=+-340 (total width 680 mm)
        for side, sx in (("left", -1), ("right", 1)):
            h_post = s3d.at(s3d.material(s3d.box(f"handle_post_{side}", 24, 48, 220), *BRASS), x=sx * 328, y=0, z=480)
            h_top = s3d.at(s3d.material(s3d.box(f"handle_top_{side}", 24, 48, 24), *BRASS), x=sx * 328, y=0, z=696)
            parts.extend([h_post, h_top])

        # Ash bed inside bowl
        ash_bed = s3d.at(s3d.material(s3d.cylinder("ash_bed", 580, 40), *ASH), z=260)
        parts.append(ash_bed)

        # Three glowing joss sticks rising to z=920
        for i, (sx, sy, sh) in enumerate(((-60, -40, 620), (0, 50, 660), (60, -30, 600))):
            stick = s3d.at(s3d.material(s3d.box(f"joss_stick_{i}", 12, 12, sh), *STICK), x=sx, y=sy, z=290)
            ember = s3d.at(s3d.material(s3d.box(f"joss_ember_{i}", 16, 16, 24), *EMBER), x=sx, y=sy, z=290 + sh)
            parts.extend([stick, ember])

    return s3d.assembly("wf_lny_bronze_incense_cauldron", *parts)
