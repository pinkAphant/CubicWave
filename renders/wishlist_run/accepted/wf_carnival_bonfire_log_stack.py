"""Conical midsummer bonfire timber stack over a glowing ember bed."""
import math
import sand3d as s3d

BARK = ("bark", "#5C3D24")
EMBER = ("light", "#FF6A1A")


def build():
    parts = []
    with s3d.facets(8):
        # Glowing ember bed seated at z=0
        ember_bed = s3d.at(
            s3d.material(s3d.cylinder("ember_bed", 1120, 120), *EMBER),
            x=0,
            y=0,
            z=0,
        )
        parts.append(ember_bed)

        # Tepee-stacked split logs (6 logs, 60 mm radial clearance from 1350 mm)
        for i in range(6):
            ang = i * 60
            rad = math.radians(ang)
            lx = int(round(320 * math.cos(rad)))
            ly = int(round(320 * math.sin(rad)))
            log = s3d.at(
                s3d.material(s3d.cylinder(f"bonfire_log_{i}", 140, 1180), *BARK),
                x=lx,
                y=ly,
                z=100,
                rx=18,
                rz=ang,
            )
            parts.append(log)

    return s3d.assembly("wf_carnival_bonfire_log_stack", *parts)
