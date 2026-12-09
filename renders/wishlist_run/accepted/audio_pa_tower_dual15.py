"""Tall dual-15 PA club speaker tower with perforated grille and horn flare."""
import sand3d as s3d

CAB = ("painted_metal", "#24282E")
GRILLE = ("steel", "#3A3F45")
TRIM = ("painted_metal", "#1B1E22")

W, D, H = 480, 440, 1080


def build():
    parts = []
    # Main cabinet (480 x 400 x 1080)
    cab = s3d.at(s3d.material(s3d.box("pa_tower_cabinet", W, 400, H), *CAB), y=20, z=0)
    parts.append(cab)

    # Perforated steel front grille (440 x 20 x 920)
    grille = s3d.at(s3d.material(s3d.box("pa_tower_grille", 440, 20, 920), *GRILLE), y=-190, z=80)
    parts.append(grille)

    # Upper horn flare (460 x 40 x 120)
    horn = s3d.at(s3d.material(s3d.box("pa_tower_horn", 460, 40, 120), *TRIM), y=-190, z=940)
    parts.append(horn)

    return s3d.assembly("audio_pa_tower_dual15", *parts)
