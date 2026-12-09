"""Pump-island trash bin and squeegee valet with paper-towel dispenser and blue fluid bucket."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
BLUE = ("plastic", "#2E5896")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D2D8E0")

WIDTH = 480
DEPTH = 480
HEIGHT = 940


def build():
    parts = []
    # Hooded trash bin (280 x 320 x 760) + sloped hood + paper-towel slot
    bin_body = s3d.at(s3d.material(s3d.box("trash_bin_body", 280, 320, 720), *PLASTIC), x=-100, y=0, z=0)
    bin_hood = s3d.at(s3d.material(s3d.wedge("trash_bin_hood", 290, 330, 80, top=120), *PLASTIC), x=-100, y=0, z=720)
    towel_slot = s3d.at(s3d.material(s3d.box("towel_dispenser_slot", 160, 24, 48), *CHROME), x=-100, y=-164, z=520)
    parts.extend([bin_body, bin_hood, towel_slot])

    # Side-mounted blue fluid bucket with squeegee (x=+140..+240 -> total width 480 mm)
    with s3d.facets(10):
        bucket = s3d.at(s3d.material(s3d.cylinder("fluid_bucket", 200, 340), *BLUE), x=140, y=0, z=0)
        bucket_rim = s3d.at(s3d.material(s3d.torus("bucket_rim", 200, 24), *BLUE), x=140, y=0, z=340)
        squeegee = s3d.at(s3d.material(s3d.box("squeegee_blade", 24, 24, 420), *RUBBER), x=140, y=0, z=340)
        parts.extend([bucket, bucket_rim, squeegee])

    return s3d.assembly("station_squeegee_trash_valet", *parts)
