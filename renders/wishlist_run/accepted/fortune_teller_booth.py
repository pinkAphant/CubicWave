"""Glass-enclosed boardwalk fortune-teller booth with velvet drape and crystal ball."""
import sand3d as s3d

OAK = ("oak", "#8C5C34")
GLASS = ("glass", "#D8EEF4")
VELVET = ("velvet", "#8C2438")
LIGHT = ("light", "#FFAA2B")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    # Four corner oak posts (780 x 740 mm footprint)
    for sx in (-360, 360):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 2040), *OAK), x=sx, y=sy, z=0))

    # Lower oak skirt panels (front open for customer)
    parts.append(s3d.at(s3d.material(s3d.box("skirt_back", 660, 24, 760), *OAK), y=340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_left", 24, 620, 760), *OAK), x=-360, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_right", 24, 620, 760), *OAK), x=360, z=0))

    # Glass showcase walls (z=760..1840)
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 660, 12, 1080), *GLASS), y=340, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 12, 620, 1080), *GLASS), x=-360, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 12, 620, 1080), *GLASS), x=360, z=760))

    # Oak counter desk (z=760..820)
    parts.append(s3d.at(s3d.material(s3d.box("counter_desk", 780, 740, 60), *OAK), z=760))

    # Velvet drape valance & pitched roof (z=1840..2040)
    parts.append(s3d.at(s3d.material(s3d.box("velvet_valance", 780, 740, 80), *VELVET), z=1840))
    parts.append(s3d.at(s3d.material(s3d.wedge("booth_roof", 780, 740, 120), *OAK), z=1920))

    # Glowing crystal ball on brass stand on counter
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crystal_stand", 120, 40), *BRASS), x=0, y=120, z=820))
        parts.append(s3d.at(s3d.material(s3d.sphere("crystal_ball", 160), *LIGHT), x=0, y=120, z=860))

    return s3d.assembly("fortune_teller_booth", *parts)
