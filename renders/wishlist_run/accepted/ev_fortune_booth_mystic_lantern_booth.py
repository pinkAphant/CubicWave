"""Stylized low-poly fortune booth (mystic lantern booth) seated at z=0."""
import sand3d as s3d

WIDTH = 1400
DEPTH = 1400
HEIGHT = 2500

IRON = ("painted_metal", "#1E1828")
VELVET = ("velvet", "#5E1A38")
GLOW = ("light", "#FF9840")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Dark wrought-iron kiosk base plinth (z=0..120)
    plinth = s3d.at(s3d.material(s3d.box("kiosk_plinth", WIDTH, DEPTH, 120), *IRON), z=0)
    parts.append(plinth)

    # Four corner wrought-iron posts (z=120..2100)
    with s3d.facets(6):
        for idx, (px, py) in enumerate(((-620, -620), (620, -620), (-620, 620), (620, 620))):
            post = s3d.at(s3d.material(s3d.cylinder(f"kiosk_post_{idx+1}", 72, 1980), *IRON), x=px, y=py, z=120)
            parts.append(post)

    # Front counter sill with velvet pad (z=920..1040)
    sill = s3d.at(s3d.material(s3d.box("fortune_counter_sill", WIDTH - 120, 320, 120), *IRON), y=-540, z=920)
    velvet_pad = s3d.at(s3d.material(s3d.box("velvet_counter_pad", WIDTH - 200, 260, 24), *VELVET), y=-540, z=1040)
    parts.extend([sill, velvet_pad])

    # Glowing stained-glass crescent moon transom (z=1760..2100)
    transom = s3d.at(s3d.material(s3d.box("moon_transom_glow", WIDTH - 160, 60, 340), *GLOW), y=-620, z=1760)
    parts.append(transom)

    # Brass crescent emblem on transom
    with s3d.facets(8):
        crescent = s3d.at(s3d.material(s3d.torus("brass_crescent_emblem", 220, 36), *BRASS), y=-656, z=1820, rx=90)
        parts.append(crescent)

    # Pitched canopy roof (z=2100..2500)
    roof = s3d.at(s3d.material(s3d.wedge("kiosk_canopy_roof", WIDTH, DEPTH, 400), *IRON), z=2100)
    parts.append(roof)

    return s3d.assembly("ev_fortune_booth_mystic_lantern_booth", *parts)
