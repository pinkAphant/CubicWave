"""Gold-spoke lowrider wire wheel seated at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")
BRASS = ("brass", "#D4A83C")


def build():
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.tube("whitewall_tire", 660, 520, 220), *RUBBER), z=330, rx=90)
        lip = s3d.at(s3d.material(s3d.tube("chrome_stepped_lip", 520, 460, 220), *CHROME), z=330, rx=90)
        hub = s3d.at(s3d.material(s3d.cylinder("spinner_hub", 110, 220), *BRASS), z=330, rx=90)
        spinner = s3d.at(s3d.material(s3d.box("knockoff_spinner", 220, 24, 24), *CHROME), y=-110, z=330)
    parts = [tire, lip, hub, spinner]
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_spoke_{i}", 10, 10, 220), *BRASS), z=330, ry=i * 45))
    return s3d.assembly("wheel_wire_spoke_lowrider", *parts)
