"""Stylized low-poly space-age bumper car with tail fins, chrome nose cone, and bubble visor."""
import sand3d as s3d

BLUE = ("painted_metal", "#3898C8")
CHROME = ("chrome", "#D6DCE4")
RUBBER = ("rubber", "#22252A")
GLASS = ("glass", "#BEE6F2")
RED = ("painted_metal", "#D6342C")


def build():
    parts = []
    with s3d.facets(12):
        # Rubber bumper surround seated at z=0
        bumper = s3d.at(s3d.material(s3d.tube("bumper_surround", 1120, 960, 180), *RUBBER), z=0)
        parts.append(bumper)

        # Main space-age blue hull (z=180..620)
        hull = s3d.at(s3d.material(s3d.box("rocket_hull", 1040, 1880, 440), *BLUE), z=180)
        parts.append(hull)

        # Chrome nose cone (z=620..920)
        nose = s3d.at(s3d.material(s3d.cone("chrome_nose_cone", 760, 300, d2=40), *CHROME), y=-940, z=620, rx=90)
        parts.append(nose)

        # Bubble visor dome (z=620..960)
        visor = s3d.at(s3d.material(s3d.dome("bubble_visor", 620, 340), *GLASS), y=120, z=620)
        parts.append(visor)

        # Twin swept tail fins (z=620..1220)
        for side, sx in [("left", -460), ("right", 460)]:
            fin = s3d.at(s3d.material(s3d.wedge(f"tail_fin_{side}", 80, 520, 600, top=20), *BLUE), x=sx, y=680, z=620)
            parts.append(fin)

        # Rear chrome exhaust thruster
        thruster = s3d.at(s3d.material(s3d.cylinder("rear_thruster", 320, 220), *CHROME), y=940, z=380, rx=90)
        parts.append(thruster)

    return s3d.assembly("ev_bumper_car_retro_rocket_car", *parts)
