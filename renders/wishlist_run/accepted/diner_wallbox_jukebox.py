"""Classic chrome diner table-side jukebox selector wallbox seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
AMBER = ("light", "#FFAA2B")
RED = ("painted_metal", "#C43228")
DARK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Wall-mount backplate seated at z=0 (320 x 180 x 380)
    parts.append(s3d.at(s3d.material(s3d.box("wallbox_backplate", 320, 24, 380), *CHROME), y=78, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wallbox_hood", 320, 156, 44), *CHROME), y=0, z=336))
    parts.append(s3d.at(s3d.material(s3d.box("wallbox_base", 320, 156, 44), *CHROME), y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wallbox_pillar_l", 36, 156, 292), *CHROME), x=-142, y=0, z=44))
    parts.append(s3d.at(s3d.material(s3d.box("wallbox_pillar_r", 36, 156, 292), *CHROME), x=142, y=0, z=44))

    # Glowing amber flip-page title card window
    parts.append(s3d.at(s3d.material(s3d.box("title_card_glow", 248, 18, 140), *AMBER), y=60, z=170))

    # 3 rows of 6 red selector buttons
    for row in range(3):
        for col in range(6):
            bx = -90 + col * 36
            bz = 60 + row * 36
            parts.append(s3d.at(s3d.material(s3d.box(f"selector_btn_{row}_{col}", 24, 24, 24), *RED), x=bx, y=54, z=bz))

    return s3d.assembly("diner_wallbox_jukebox", *parts)
