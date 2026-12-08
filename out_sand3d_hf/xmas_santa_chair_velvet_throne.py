import sand3d as s3d

W, D, H = 920, 860, 1480
GOLD = ("brass", "#d4a843")
RED = ("velvet", "#b82525")
SNOW = ("snow", "#faf7f2")

def build():
    parts = []
    with s3d.facets(8):
        for x in (-350, 350):
            for y in (-300, 300):
                leg = s3d.loft("carved_cabriole_leg", s3d.at(s3d.circle(70), x=x, y=y, z=0), s3d.at(s3d.circle(42), x=x + (25 if x > 0 else -25), y=y, z=170), s3d.at(s3d.circle(82), x=x, y=y, z=410))
                parts.append(s3d.material(leg, *GOLD))
        parts.append(s3d.at(s3d.material(s3d.box("gilded_seat_frame", 820, 720, 100), *GOLD), z=410))
        parts.append(s3d.at(s3d.material(s3d.box("tufted_velvet_seat", 720, 650, 130), *RED), z=510))
        for x in (-400, 400):
            parts.append(s3d.at(s3d.material(s3d.cylinder("scrolled_back_upright", 60, 820), *GOLD), x=x, y=290, z=510))
            parts.append(s3d.at(s3d.material(s3d.cylinder("padded_arm_support", 54, 230), *GOLD), x=x, y=-230, z=510))
            parts.append(s3d.at(s3d.material(s3d.cylinder("plush_arm_roll", 120, 860), *SNOW), x=x, y=360, z=740, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("tufted_high_back_velvet", 720, 110, 690), *RED), y=290, z=570))
        parts.append(s3d.at(s3d.material(s3d.torus("scrolled_high_back_crown", 690, 54), *GOLD), y=290, z=1108, rx=90))
        for x in (-220, 0, 220):
            for z in (800, 1030):
                parts.append(s3d.at(s3d.material(s3d.sphere("velvet_tuft_button", 28), *RED), x=x, y=225, z=z))
    return s3d.assembly("xmas_santa_chair_velvet_throne", *parts)
