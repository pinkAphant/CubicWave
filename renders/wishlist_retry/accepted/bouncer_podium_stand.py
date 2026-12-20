"""Angled VIP host/bouncer podium seated at z=0 with clipboard shelf and lower cabinet."""
import sand3d as s3d

DARK = ("painted_metal", "#24282E")
NEON = ("light", "#FF44CC")
STEEL = ("brushed_steel", "#B8C0C8")
PAPER = ("plastic", "#F4F4F0")


def build():
    parts = []
    # Base plinth (520 x 520 x 60)
    parts.append(s3d.at(s3d.material(s3d.box("podium_base", 520, 520, 60), *DARK), z=0))
    # Lower cabinet (460 x 420 x 820)
    parts.append(s3d.at(s3d.material(s3d.box("podium_cabinet", 460, 420, 820), *DARK), z=60))
    # Angled reading top (520 x 480 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("podium_top", 520, 480, 120), *DARK), z=880))
    # Front neon trim strip (480 x 20 x 40)
    parts.append(s3d.at(s3d.material(s3d.box("podium_neon_trim", 480, 20, 40), *NEON), y=-214, z=820))
    # Clipboard shelf (240 x 180 x 16) + guest list paper (200 x 140 x 10)
    parts.append(s3d.at(s3d.material(s3d.box("clipboard_shelf", 240, 180, 16), *STEEL), y=-220, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("guest_list_paper", 200, 140, 10), *PAPER), y=-220, z=916))
    # Gooseneck mic stem + head
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("podium_mic_stem", 16, 180), *STEEL), x=140, y=80, z=1000))
        parts.append(s3d.at(s3d.material(s3d.sphere("podium_mic_head", 44), *DARK), x=140, y=80, z=1160))

    return s3d.assembly("bouncer_podium_stand", *parts)
