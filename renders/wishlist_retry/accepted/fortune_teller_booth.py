"""Glass-enclosed boardwalk fortune-teller booth with velvet drape and glowing crystal ball."""
import sand3d as s3d

OAK = ("oak", "#8C5C34")
GLASS = ("glass", "#D8EEF4")
VELVET = ("velvet", "#8C2438")
GLOW = ("light", "#FFAA2B")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    # Octagonal oak base plinth seated at z=0
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("octagonal_oak_plinth", 780, 120), *OAK), z=0)
        parts.append(plinth)

    # Four corner oak posts (z=120..1920)
    for idx, (px, py) in enumerate([(-280, -280), (280, -280), (-280, 280), (280, 280)]):
        post = s3d.at(s3d.material(s3d.box(f"oak_corner_post_{idx+1}", 56, 56, 1800), *OAK), x=px, y=py, z=120)
        parts.append(post)

    # Oak counter desk (z=840..900)
    counter = s3d.at(s3d.material(s3d.box("oak_counter_desk", 640, 560, 60), *OAK), y=-40, z=840)
    parts.append(counter)

    # Glass showcase panels (front, back, left, right)
    glass_front = s3d.at(s3d.material(s3d.box("glass_showcase_front", 520, 12, 960), *GLASS), y=-280, z=900)
    glass_back = s3d.at(s3d.material(s3d.box("glass_showcase_back", 520, 12, 960), *GLASS), y=280, z=900)
    glass_left = s3d.at(s3d.material(s3d.box("glass_showcase_left", 12, 520, 960), *GLASS), x=-280, z=900)
    glass_right = s3d.at(s3d.material(s3d.box("glass_showcase_right", 12, 520, 960), *GLASS), x=280, z=900)
    parts.extend([glass_front, glass_back, glass_left, glass_right])

    # Velvet drape canopy & glowing crystal ball
    with s3d.facets(8):
        drape = s3d.at(s3d.material(s3d.cone("velvet_drape_canopy", 760, 120, d2=220), *VELVET), z=1920)
        ball = s3d.at(s3d.material(s3d.sphere("crystal_ball_glow", 140), *GLOW), y=-40, z=900)
        parts.extend([drape, ball])

    return s3d.assembly("fortune_teller_booth", *parts)
