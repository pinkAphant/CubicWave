"""Lunar New Year zodiac statue: granite plinth with a stout walnut wild boar."""
import sand3d as s3d

GRANITE = ("rock", "#6E7075")
WALNUT = ("walnut", "#5C3A24")
TUSK = ("ceramic", "#F2ECE0")
EYE = ("glossy_plastic", "#1E2024")


def build():
    parts = []
    # 340 x 460 x 180 mm granite plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("granite_plinth", 340, 460, 180), *GRANITE), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Stout walnut boar body (z = 180..560)
        boar_body = s3d.at(s3d.material(s3d.sphere("boar_body", 340), *WALNUT), z=180)
        # Head (z = 420..680)
        boar_head = s3d.at(s3d.material(s3d.sphere("boar_head", 220), *WALNUT), y=-150, z=420)
        # Snout (y = -380..-220)
        boar_snout = s3d.at(s3d.material(s3d.cylinder("boar_snout", 110, 160), *WALNUT), y=-220, z=480, rx=90)
        # Twin upturned ceramic tusks (y = -380..-260)
        tusk_l = s3d.at(s3d.material(s3d.cone("boar_tusk_l", 44, 120), *TUSK), x=-48, y=-260, z=520, rx=-90)
        tusk_r = s3d.at(s3d.material(s3d.cone("boar_tusk_r", 44, 120), *TUSK), x=48, y=-260, z=520, rx=-90)
        # Twin pointed ears (z = 620..780)
        ear_l = s3d.at(s3d.material(s3d.cone("boar_ear_l", 70, 160), *WALNUT), x=-65, y=-110, z=620)
        ear_r = s3d.at(s3d.material(s3d.cone("boar_ear_r", 70, 160), *WALNUT), x=65, y=-110, z=620)
        # Eyes
        eye_l = s3d.at(s3d.material(s3d.sphere("boar_eye_l", 28), *EYE), x=-55, y=-240, z=540)
        eye_r = s3d.at(s3d.material(s3d.sphere("boar_eye_r", 28), *EYE), x=55, y=-240, z=540)
        # Curled tail at rear (+Y)
        tail = s3d.at(s3d.material(s3d.torus("boar_tail", 70, 24), *WALNUT), y=170, z=420, rx=90)

    parts.extend([boar_body, boar_head, boar_snout, tusk_l, tusk_r, ear_l, ear_r, eye_l, eye_r, tail])
    return s3d.assembly("wf_lny_zodiac_boar_plinth", *parts)
