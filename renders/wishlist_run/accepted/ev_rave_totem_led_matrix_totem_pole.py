"""Stylized low-poly rave totem: weighted festival pole with double-sided pixel-art LED diamond sign."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
SIGN = ("plastic", "#181C24")
LED = ("light", "#40FF80")
LED_ALT = ("light", "#FF40A0")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("festival_base", 580, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("festival_pole", 90, 2100), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_collar", 140, 60), *STEEL), z=2180))
    # Double-sided pixel-art LED diamond sign (580 wide, 580 tall, z=2070..2650)
    parts.append(s3d.at(s3d.material(s3d.box("sign_frame", 580, 60, 580), *SIGN), z=2070))
    # Pixel-art LED matrix blocks on front and back
    for sy in (-36, 36):
        for i, (px, pz, mat) in enumerate([
            (0, 2360, LED), (-120, 2240, LED_ALT), (120, 2240, LED_ALT),
            (0, 2120, LED), (-180, 2360, LED), (180, 2360, LED),
        ]):
            parts.append(s3d.at(s3d.material(s3d.box(f"led_{i}_{sy}", 80, 12, 80), *mat), x=px, y=sy, z=pz))
    return s3d.assembly("ev_rave_totem_led_matrix_totem_pole", *parts)
