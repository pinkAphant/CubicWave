"""Open-air oak awning over a cast-iron kettle corn cauldron with paddle and corn bin."""
import sand3d as s3d

OAK = ("oak", "#885C34")
STEEL = ("steel", "#2E3238")
CORN = ("pine", "#E8B830")
RED = ("painted_metal", "#C83228")

WIDTH = 1650
DEPTH = 1200
HEIGHT = 2150


def build():
    parts = []
    # Four oak corner posts seated at z=0
    with s3d.facets(8):
        for i, (px, py) in enumerate(((-740, -520), (740, -520), (-740, 520), (740, 520))):
            post = s3d.at(s3d.material(s3d.cylinder(f"oak_post_{i}", 84, HEIGHT - 120), *OAK), x=px, y=py, z=0)
            parts.append(post)

    # Counter apron box
    counter = s3d.at(s3d.material(s3d.box("kiosk_counter", WIDTH - 120, DEPTH - 160, 860), *OAK), z=0)
    parts.append(counter)

    # Huge cast-iron popping kettle on counter
    with s3d.facets(12):
        kettle = s3d.at(s3d.material(s3d.sphere("popping_kettle", 560), *STEEL), x=-280, y=0, z=860)
        kettle_lid = s3d.at(s3d.material(s3d.cone("kettle_lid", 580, 140, d2=80), *STEEL), x=-280, y=0, z=1340)
        parts.extend([kettle, kettle_lid])

    # Wooden paddle resting on counter
    paddle = s3d.at(s3d.material(s3d.box("corn_paddle", 180, 90, 24), *OAK), x=180, y=-120, z=860)
    parts.append(paddle)

    # Bagged-corn display bin on right counter
    corn_bin = s3d.at(s3d.material(s3d.box("corn_display_bin", 360, 360, 240), *RED), x=420, y=80, z=860)
    corn_fill = s3d.at(s3d.material(s3d.box("corn_fill", 320, 320, 80), *CORN), x=420, y=80, z=1080)
    parts.extend([corn_bin, corn_fill])

    # Open-air pitched oak awning roof
    roof = s3d.at(s3d.material(s3d.wedge("kiosk_awning_roof", WIDTH, DEPTH, 220, top=120), *OAK), z=HEIGHT - 220)
    parts.append(roof)

    return s3d.assembly("ev_carnival_kiosk_kettle_corn_cauldron", *parts)
