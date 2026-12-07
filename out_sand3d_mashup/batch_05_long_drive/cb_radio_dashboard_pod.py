"""Angled sheet-metal dashboard radio pod housing a CB transceiver and 4 toggle switches (290x220x165 mm)."""
import sand3d as s3d

POD_RUST = ("steel", "#5C4A3E")
CB_BLK = ("painted_metal", "#24262A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.material(s3d.wedge("dash_pod", 290, 220, 160, top=120), *POD_RUST))
    parts.append(s3d.at(s3d.material(s3d.box("cb_face", 195, 24, 64), *CB_BLK), x=-25, y=-95, z=68))
    # Row of 4 chrome toggle switches
    with s3d.facets(10):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tog_{i}", 10, 28), *CHROME), x=-90 + i * 44, y=-102, z=32, rx=75))
    asm = s3d.assembly("cb_radio_dashboard_pod", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
