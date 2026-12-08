"""Trucker dashboard CB radio with coiled mic seated at z=0."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#242628")
FACEPLATE = ("chrome", "#CFD6DC")
LED = ("light", "#FF6828")
DARK = ("painted_metal", "#141618")


def build():
    parts = []
    # Main CB chassis (190 x 150 x 76)
    parts.append(s3d.at(s3d.material(s3d.box("cb_chassis", 190, 150, 76), *CHASSIS), y=45, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cb_faceplate", 174, 12, 60), *FACEPLATE), y=-33, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("cb_led", 24, 10, 14), *LED), x=-56, y=-36, z=34))
    parts.append(s3d.at(s3d.material(s3d.box("cb_vu", 64, 10, 22), *DARK), x=34, y=-36, z=30))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cb_knob", 22, 16), *DARK), x=-56, y=-40, z=14, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cb_mic", 34, 110), *DARK), x=122, y=45, z=0))
    return s3d.assembly("cockpit_cb_radio_transceiver", *parts)
