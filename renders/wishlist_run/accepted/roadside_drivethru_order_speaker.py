"""Drive-thru intercom order post with speaker grille, call button, and weather hood."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
DARK = ("painted_metal", "#22252A")
BUTTON = ("light", "#FFE88A")


def build():
    parts = []
    # Base flange seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 240, 240, 36), *RED), z=0))
    # Angled steel pedestal column (z=36..1120)
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 110, 110, 1084), *RED), z=36))
    # Intercom head box (480 x 220 x 320 at z=1120..1440)
    parts.append(s3d.at(s3d.material(s3d.box("intercom_head", 480, 220, 320), *RED), z=1120))
    # Perforated speaker grille (recessed dark plate on front face)
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 220, 24, 220), *DARK), x=-90, y=-116, z=1170))
    # Call button (>=10 mm proud of front face)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("call_button", 56, 24), *BUTTON), x=130, y=-104, z=1260, rx=90))
    # Weather hood overhanging front and sides (z=1440..1480)
    parts.append(s3d.at(s3d.material(s3d.box("weather_hood", 480, 420, 40), *RED), y=-100, z=1440))

    return s3d.assembly("roadside_drivethru_order_speaker", *parts)
