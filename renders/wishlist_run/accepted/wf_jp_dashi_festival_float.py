"""Two-story wheeled dashi matsuri festival float with carved timber carriage, red brocade curtains, and lantern stage."""
import sand3d as s3d

OAK = ("oak", "#5A3520")
BROCADE = ("fabric", "#B81D24")
GOLD = ("brass", "#D4A446")
LANTERN = ("light", "#FFD270")
IRON = ("steel", "#2E3238")

WHEEL_D = 620
WHEEL_W = 110


def build():
    parts = []
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-1180, -620), (1180, -620), (-1180, 620), (1180, 620))):
            wheel = s3d.at(s3d.cylinder(f"carriage_wheel_{i}", WHEEL_D, WHEEL_W), x=wx - WHEEL_W // 2, y=wy, z=310, ry=90)
            parts.append(s3d.material(wheel, *OAK))
            hub = s3d.at(s3d.cylinder(f"wheel_hub_{i}", 160, WHEEL_W + 24), x=wx - WHEEL_W // 2 - 12, y=wy, z=310, ry=90)
            parts.append(s3d.material(hub, *IRON))

    # Lower oak carriage deck (z=620..1080)
    deck = s3d.at(s3d.box("carriage_deck", 2800, 1450, 460), z=620)
    parts.append(s3d.material(deck, *OAK))

    # Lower red brocade curtain skirt & corner posts
    skirt = s3d.at(s3d.box("brocade_skirt", 2680, 1340, 380), z=1080)
    parts.append(s3d.material(skirt, *BROCADE))

    for i, (px, py) in enumerate(((-1280, -600), (1280, -600), (-1280, 600), (1280, 600))):
        post = s3d.at(s3d.box(f"lower_post_{i}", 110, 110, 1120), x=px, y=py, z=1080)
        parts.append(s3d.material(post, *OAK))

    # Upper lantern stage deck (z=2200..2360) + canopy roof (z=2720..2950)
    upper_deck = s3d.at(s3d.box("upper_stage_deck", 2400, 1200, 160), z=2200)
    parts.append(s3d.material(upper_deck, *OAK))

    canopy = s3d.at(s3d.box("canopy_roof", 2600, 1360, 230), z=2720)
    parts.append(s3d.material(canopy, *BROCADE))

    # Glowing lanterns on upper stage
    for i, lx in enumerate((-800, 0, 800)):
        lantern = s3d.at(s3d.box(f"stage_lantern_{i}", 260, 260, 360), x=lx, y=0, z=2360)
        parts.append(s3d.material(lantern, *LANTERN))

    return s3d.assembly("wf_jp_dashi_festival_float", *parts)
