"""Industrial rooftop HVAC chiller with twin fan shrouds."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#23282D")


def build():
    parts = []
    skid = s3d.material(s3d.box("chiller_skid_base", 1200, 1150, 100), *DARK)
    body = s3d.material(s3d.at(s3d.box("chiller_main_body", 1120, 1080, 1000), z=100), *GRAY)
    parts.extend([skid, body])
    for i, x in enumerate((-290, 290)):
        shroud = s3d.material(s3d.at(s3d.extrude(f"fan_shroud_{i}", s3d.polygon(8, 440), 120), x=x, z=1100), *YELLOW)
        hub = s3d.material(s3d.at(s3d.extrude(f"fan_hub_{i}", s3d.polygon(8, 160), 60), x=x, z=1180), *DARK)
        parts.extend([shroud, hub])
    for i, z in enumerate((240, 420, 600, 780)):
        parts.append(s3d.material(s3d.at(s3d.box(f"louver_{i}", 1040, 30, 40), y=-555, z=z), *DARK))
    return s3d.assembly("roof_haz_hvac_chiller", *parts)
