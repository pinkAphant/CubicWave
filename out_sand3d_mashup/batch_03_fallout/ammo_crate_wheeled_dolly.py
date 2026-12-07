"""Wheeled heavy-ordnance rolling armory ammo crate (1080x580x540mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#525A4E")
TRIM = ("painted_metal", "#2C3034")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("caster_-420_-230", 110, 44), *STEEL), x=-420, y=-230, z=54, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("caster_-420_230", 110, 44), *STEEL), x=-420, y=230, z=54, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("caster_420_-230", 110, 44), *STEEL), x=420, y=-230, z=54, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("caster_420_230", 110, 44), *STEEL), x=420, y=230, z=54, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("crate_body", 1080, 580, 350), *BODY), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 1100, 600, 80), *TRIM), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("latch_l", 54, 24, 96), *BRASS), x=-270, y=-298, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("latch_r", 54, 24, 96), *BRASS), x=270, y=-298, z=400))
    return s3d.assembly("ammo_crate_wheeled_dolly", *parts)
