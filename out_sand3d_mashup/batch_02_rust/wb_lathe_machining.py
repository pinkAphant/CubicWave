"""Metalworking lathe workbench with headstock, tailstock, and chip pan 1820x800x1340 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#485E54")
STEEL = ("steel", "#383D42")
CHROME = ("chrome", "#C0C8D0")
MOTOR = ("painted_metal", "#8C3A2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cab_l", 480, 680, 780), *BODY), x=-620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_r", 420, 680, 780), *BODY), x=640, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("chip_pan", 1820, 780, 60), *STEEL), z=780))
    parts.append(s3d.at(s3d.material(s3d.box("bed_ways", 1620, 240, 120), *CHROME), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("headstock", 420, 380, 380), *BODY), x=-640, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("carriage", 240, 340, 180), *MOTOR), x=-40, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("tailstock", 260, 260, 280), *BODY), x=620, z=960))
    return s3d.assembly("wb_lathe_machining", *parts)
