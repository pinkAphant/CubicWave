"""Windshield-suction radar detector pod with laser lens and alert bar."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
ALERT = ("light", "#ff3828")
GLASS = ("glass", "#d8eef4")


def build():
    parts = []
    # Suction bracket seated at z=0
    bracket = s3d.at(s3d.material(s3d.box("suction_bracket", 48, 24, 12), *GLASS), y=-42, z=0)
    parts.append(bracket)

    # Main wedge unit (90 x 120 x 30)
    body = s3d.at(s3d.material(s3d.box("detector_body", 90, 120, 30), *PLASTIC), z=12)
    parts.append(body)

    # Front laser lens (facets(8))
    with s3d.facets(8):
        lens = s3d.at(s3d.material(s3d.cylinder("laser_lens", 24, 10), *GLASS), y=-60, z=27, rx=90)
        parts.append(lens)

    # Red alert bar on top
    alert_bar = s3d.at(s3d.material(s3d.box("alert_bar", 64, 16, 10), *ALERT), y=24, z=42)
    parts.append(alert_bar)

    return s3d.assembly("cockpit_radar_detector_pod", *parts)
