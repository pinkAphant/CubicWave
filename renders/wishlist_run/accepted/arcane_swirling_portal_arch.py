"""Swirling Rune Portal Archway 2100x720x2560 mm seated at z=0: stepped rock dais, carved horseshoe stone arch etched with glowing runes and vortex disc."""
import sand3d as s3d

ROCK = ("rock", "#484C54")
RUNE = ("light", "#A858FF")
VORTEX = ("light", "#6E28C9")


def build():
    parts = []
    # Stepped rock dais (2100 x 720 x 240)
    dais_1 = s3d.at(s3d.material(s3d.box("dais_step_1", 2100, 720, 120), *ROCK), z=0)
    dais_2 = s3d.at(s3d.material(s3d.box("dais_step_2", 1860, 600, 120), *ROCK), z=120)
    parts.extend([dais_1, dais_2])

    # Carved horseshoe stone arch (2000 x 360 x 2320)
    for side, sx in [("left", -820), ("right", 820)]:
        pier = s3d.at(s3d.material(s3d.box(f"arch_pier_{side}", 360, 360, 1320), *ROCK), x=sx, z=240)
        parts.append(pier)
    arch_top = s3d.at(s3d.material(s3d.box("arch_lintel", 2000, 360, 280), *ROCK), z=1560)
    arch_crown = s3d.at(s3d.material(s3d.box("arch_crown", 1240, 320, 240), *ROCK), z=1840)
    parts.extend([arch_top, arch_crown])

    # Glowing rune inlays on piers
    for side, sx in [("left", -820), ("right", 820)]:
        rune = s3d.at(s3d.material(s3d.box(f"rune_inlay_{side}", 60, 24, 760), *RUNE), x=sx, y=-186, z=560)
        parts.append(rune)

    # Swirling arcane vortex disc (d=1320, facets(12))
    with s3d.facets(12):
        vortex = s3d.at(s3d.material(s3d.cylinder("portal_vortex", 1320, 80), *VORTEX), x=0, y=40, z=900, rx=90)
        parts.append(vortex)

    return s3d.assembly("arcane_swirling_portal_arch", *parts)
