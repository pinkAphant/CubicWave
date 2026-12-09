"""Faceted gaming wireless receiver dongle with glowing chevron strip."""
import sand3d as s3d

PLASTIC = ("plastic", "#26282E")
LIGHT = ("light", "#4CE8FF")
GOLD = ("brass", "#E0B43E")


def build():
    parts = []
    # Main faceted dongle body (68 x 24 x 14)
    body = s3d.at(s3d.material(s3d.box("dongle_body", 68, 24, 14), *PLASTIC), z=0)
    parts.append(body)

    # Glowing angular chevron strip on top
    chevron = s3d.at(s3d.material(s3d.box("rgb_chevron", 36, 10, 10), *LIGHT), x=4, z=4)
    parts.append(chevron)

    # Gold-plated USB plug protruding from -X end
    usb_plug = s3d.at(s3d.material(s3d.box("usb_plug", 12, 14, 6), *GOLD), x=-38, z=4)
    parts.append(usb_plug)

    return s3d.assembly("usb_dongle_rgb_gaming", *parts)
