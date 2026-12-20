"""Life-size painted wooden nutcracker soldier seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C92020")
BLACK = ("painted_metal", "#1E2025")
WHITE = ("birch", "#F4F2EC")
SKIN = ("birch", "#E8B890")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # Boots seated at z=0
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"boot_{sx}", 110, 220, 120), *BLACK), x=sx * 75, y=-40, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 86, 420), *BLACK), x=sx * 75, z=120))
        # Tunic torso
        parts.append(s3d.at(s3d.material(s3d.box("tunic", 320, 200, 480), *RED), z=540))
        parts.append(s3d.at(s3d.material(s3d.box("belt", 330, 210, 50), *GOLD), z=620))
        # Arms
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"arm_{sx}", 70, 70, 340), *RED), x=sx * 195, z=680))
        # Head
        parts.append(s3d.at(s3d.material(s3d.box("head", 180, 170, 200), *SKIN), z=1020))
        parts.append(s3d.at(s3d.material(s3d.box("beard", 150, 60, 180), *WHITE), y=-95, z=900))
        parts.append(s3d.at(s3d.material(s3d.box("shako_hat", 200, 190, 250), *BLACK), z=1220))
        parts.append(s3d.at(s3d.material(s3d.box("hat_visor", 210, 60, 24), *GOLD), y=-110, z=1230))
        # Hinged lower jaw
        jaw = s3d.at(s3d.material(s3d.box("jaw_hinge", 120, 80, 60), *WHITE), y=-100, z=1000)
        parts.append(s3d.joint("jaw_hinge", jaw, on=s3d.bbox(parts[10], "-Y-Z"), kind="revolute", axis="X", range=(0, 35)))

    return s3d.assembly("wf_euro_nutcracker_giant", *parts)
