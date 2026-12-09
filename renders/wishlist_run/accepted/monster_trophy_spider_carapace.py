"""Giant Spider Carapace Trophy 920x880x680 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5E3E28")
CHITIN = ("painted_metal", "#2A2430")
FANG = ("ceramic", "#E8E2D4")


def build():
    parts = []
    # Oak floor frame mounting plaque seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("trophy_plaque", 920, 880, 48), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_rim_f", 920, 36, 32), *OAK), y=-422, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_rim_b", 920, 36, 32), *OAK), y=422, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_rim_l", 36, 808, 32), *OAK), x=-442, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_rim_r", 36, 808, 32), *OAK), x=442, z=48))

    with s3d.facets(8):
        # Glossy chitin spider thorax & abdomen
        parts.append(s3d.at(s3d.material(s3d.sphere("spider_abdomen", 340), *CHITIN), y=120, z=140))
        parts.append(s3d.at(s3d.material(s3d.sphere("spider_thorax", 220), *CHITIN), y=-110, z=180))
        parts.append(s3d.at(s3d.material(s3d.sphere("spider_head", 130), *CHITIN), y=-240, z=220))

        # Eight curled legs (4 per side)
        for i, ly in enumerate((-160, -60, 40, 140)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_l_{i}", 260, 28, 28), *CHITIN), x=-220, y=ly, z=220, ry=-25))
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_r_{i}", 260, 28, 28), *CHITIN), x=220, y=ly, z=220, ry=25))

        # Twin fangs
        parts.append(s3d.at(s3d.material(s3d.cone("fang_l", 36, 90), *FANG), x=-36, y=-290, z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("fang_r", 36, 90), *FANG), x=36, y=-290, z=160))

    return s3d.assembly("monster_trophy_spider_carapace", *parts)
