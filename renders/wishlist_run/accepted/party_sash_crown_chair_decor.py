"""party_sash_crown_chair_decor — 480x480x920 mm chiavari party chair draped in sequin sash & balloons seated at z=0: gilded brass spindle-back chiavari chair tied with a velvet bow sash and tethered helium balloon."""
import sand3d as s3d

BRASS = ("brass", "#d4a843")
VELVET = ("velvet", "#f472b6")
BALLOON = ("glossy_plastic", "#f472b6")
BALLOON2 = ("glossy_plastic", "#facc15")
STRING = ("fabric", "#f8fafc")


def build():
    parts = []
    # chiavari chair frame (480 x 480 x 920)
    for sx in (-220, 220):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 36, 36, 440), *BRASS), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_frame", 480, 480, 40), *BRASS), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 440, 440, 60), *VELVET), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("back_rail", 480, 36, 40), *BRASS), y=222, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("back_mid", 480, 30, 30), *BRASS), y=222, z=680))
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_post_{sx}", 36, 36, 440), *BRASS), x=sx, y=222, z=480))
    for i, sx in enumerate((-150, -75, 0, 75, 150)):
        parts.append(s3d.at(s3d.material(s3d.box(f"spindle_{i}", 20, 20, 400), *BRASS), x=sx, y=222, z=480))
    # draped velvet sash across the backrest + bow
    parts.append(s3d.at(s3d.material(s3d.box("sash_band", 480, 20, 90), *VELVET), y=200, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("sash_knot", 70, 30, 70), *VELVET), y=185, z=630))
    parts.append(s3d.at(s3d.material(s3d.box("sash_loop_l", 90, 24, 60), *VELVET), x=-75, y=188, z=635))
    parts.append(s3d.at(s3d.material(s3d.box("sash_loop_r", 90, 24, 60), *VELVET), x=75, y=188, z=635))
    # tethered helium balloon rising above the chair back
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("balloon", 180), *BALLOON), x=140, y=140, z=740))
        parts.append(s3d.at(s3d.material(s3d.sphere("balloon_small", 120), *BALLOON2), x=-150, y=120, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("balloon_string", 10, 10, 260), *STRING), x=140, y=140, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("balloon_string2", 10, 10, 320), *STRING), x=-150, y=120, z=480))
    return s3d.assembly("party_sash_crown_chair_decor", *parts)
