"""Stylized low-poly red carpet press mic flag stand seated at z=0 (520x520x1450 mm)."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
RED = ("plastic", "#E83828")
FOAM = ("foam", "#24262A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("mic_base", 520, 44), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mic_pole", 32, 1280), *STEEL), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mic_head", 64, 126), *FOAM), z=1324))
    parts.append(s3d.at(s3d.material(s3d.box("press_flag_cube", 220, 220, 220), *RED), z=1080))
    return s3d.assembly("ev_red_carpet_press_mic_flag_stand", *parts)
