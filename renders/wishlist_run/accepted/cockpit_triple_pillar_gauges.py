"""A-pillar triple boost/oil/temp gauge pod with chrome-rimmed analog dials."""
import sand3d as s3d

PLASTIC = ("plastic", "#26282C")
CHROME = ("chrome", "#CFD6DC")
DIAL = ("plastic", "#141618")
BACKLIGHT = ("light", "#FF9A28")

W, D, H = 140, 260, 320


def build():
    parts = []
    # Contoured plastic A-pillar pod seated at z=0
    pod_base = s3d.at(s3d.material(s3d.box("pillar_pod_base", W, D, 24), *PLASTIC), z=0)
    pod_back = s3d.at(s3d.material(s3d.box("pillar_pod_back", W, 24, H - 24), *PLASTIC), y=D // 2 - 12, z=24)
    pod_top = s3d.at(s3d.material(s3d.box("pillar_pod_top", W, D, 24), *PLASTIC), z=H - 24)
    parts.extend([pod_base, pod_back, pod_top])

    # Three chrome-rimmed analog dials with orange backlights
    with s3d.facets(12):
        for idx, dz in enumerate((64, 140, 216)):
            bezel = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_bezel_{idx}", 104, 16), *CHROME),
                y=-104, z=dz, rx=90,
            )
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"analog_dial_{idx}", 86, 12), *DIAL),
                y=-108, z=dz, rx=90,
            )
            glow = s3d.at(
                s3d.material(s3d.cylinder(f"backlight_arc_{idx}", 64, 10), *BACKLIGHT),
                y=-112, z=dz, rx=90,
            )
            parts.extend([bezel, dial, glow])

    return s3d.assembly("cockpit_triple_pillar_gauges", *parts)
