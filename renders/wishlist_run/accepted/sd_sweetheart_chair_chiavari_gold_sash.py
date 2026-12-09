"""Gold Chiavari wedding banquet chair with blush chiffon backrest sash (440x460x940 mm)."""
import sand3d as s3d

GOLD = ("painted_metal", "#D6A83A")
VELVET = ("velvet", "#F6F2EC")
CHIFFON = ("fabric", "#E89EB4")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-190, 190):
            for sy in (-190, 190):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 34, 420), *GOLD), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("seat_frame", 440, 460, 40), *GOLD), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 400, 420, 60), *VELVET), z=460))
        for sx in (-190, 190):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"back_post_{sx}", 34, 480), *GOLD), x=sx, y=190, z=460))
        parts.append(s3d.at(s3d.material(s3d.box("back_rail", 440, 30, 40), *GOLD), y=190, z=900))
        parts.append(s3d.at(s3d.material(s3d.box("chiffon_sash", 220, 16, 380), *CHIFFON), y=170, z=520))
    return s3d.assembly("sd_sweetheart_chair_chiavari_gold_sash", *parts)
