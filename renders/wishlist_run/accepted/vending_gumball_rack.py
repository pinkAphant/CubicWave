"""Four-head chrome stand-mounted gumball & capsule vending rack."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")
GUMBALL = ("plastic", "#FF4E8A")
BASE = ("painted_metal", "#2A2E34")


def build():
    parts = []
    # Central chrome pedestal column (680 x 380 x 1280)
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 680, 380, 40), *BASE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 120, 120, 1040), *CHROME), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("cross_arm", 620, 80, 60), *CHROME), z=1080))

    with s3d.facets(8):
        for i, hx in enumerate((-240, -80, 80, 240)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"globe_{i}", 140, 160), *GLASS), x=hx, z=1120))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"gumballs_{i}", 110), *GUMBALL), x=hx, z=1130))

    return s3d.assembly("vending_gumball_rack", *parts)
