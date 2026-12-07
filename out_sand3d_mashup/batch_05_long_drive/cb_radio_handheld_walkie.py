"""Handheld 40-channel CB walkie-talkie transceiver with extended telescoping whip antenna (88x62x560 mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#26282C")
GRILLE = ("steel", "#5A5E64")
CHROME = ("chrome", "#CFD6DC")
PTT = ("plastic", "#C43228")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("handset", 78, 56, 225), *PLASTIC), 8))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 60, 8, 86), *GRILLE), y=-28, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("ptt_btn", 14, 24, 52), *PTT), x=-42, z=135))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ant_base", 18, 35), *PLASTIC), x=20, z=225))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ant_whip", 7, 300), *CHROME), x=20, z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vol_knob", 20, 22), *PLASTIC), x=-16, z=225))
    asm = s3d.assembly("cb_radio_handheld_walkie", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
