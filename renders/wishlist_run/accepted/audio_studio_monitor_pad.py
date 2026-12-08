"""Two-way painted_metal studio monitor speaker seated on a foam isolation wedge with yellow woofer cone."""
import sand3d as s3d

METAL = ("painted_metal", "#24282E")
FOAM = ("foam", "#383C42")
YELLOW = ("plastic", "#E8B828")
DARK = ("rubber", "#181A1E")


def build():
    parts = []
    # Foam isolation wedge base (220 x 260 x 40 at z=0)
    wedge = s3d.at(s3d.material(s3d.box("foam_isolation_wedge", 220, 260, 40), *FOAM), z=0)
    parts.append(wedge)

    # Main speaker cabinet (220 x 220 x 300 at z=40)
    cab = s3d.at(s3d.material(s3d.box("speaker_cabinet", 220, 220, 300), *METAL), z=40)
    parts.append(cab)

    # Recessed front baffle + yellow woofer cone + dark tweeter
    baffle = s3d.at(s3d.material(s3d.box("front_baffle", 200, 16, 280), *DARK), y=-112, z=50)
    woofer = s3d.at(s3d.material(s3d.box("woofer_cone", 140, 14, 140), *YELLOW), y=-116, z=70)
    tweeter = s3d.at(s3d.material(s3d.box("tweeter_dome", 64, 14, 64), *DARK), y=-116, z=240)
    parts.extend([baffle, woofer, tweeter])

    return s3d.assembly("audio_studio_monitor_pad", *parts)
