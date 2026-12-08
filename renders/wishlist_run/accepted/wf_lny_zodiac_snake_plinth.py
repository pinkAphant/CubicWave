"""Lunar New Year zodiac statue: lacquered plinth with a spiraling copper cobra."""
import sand3d as s3d

PLINTH = ("walnut", "#4A2C2A")
COPPER = ("copper", "#C46D3B")
BAMBOO = ("leaf", "#4E8A3A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.box("plinth_base", 340, 340, 180), *PLINTH))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bamboo_stalk", 60, 520), *BAMBOO), z=180))
        # coiled cobra body rising around the stalk
        for i, (d, z) in enumerate([(220, 180), (190, 260), (160, 340), (130, 420)]):
            parts.append(s3d.at(s3d.material(s3d.torus(f"coil_{i}", d, 60), *COPPER), z=z))
        parts.append(s3d.at(s3d.material(s3d.cone("cobra_hood", 170, 140, d2=60), *COPPER), z=480))
        parts.append(s3d.at(s3d.material(s3d.sphere("cobra_head", 90), *COPPER), z=620))
        parts.append(s3d.at(s3d.material(s3d.sphere("cobra_eye_l", 20), *BAMBOO), x=-25, y=-38, z=660))
        parts.append(s3d.at(s3d.material(s3d.sphere("cobra_eye_r", 20), *BAMBOO), x=25, y=-38, z=660))
    return s3d.assembly("wf_lny_zodiac_snake_plinth", *parts)
