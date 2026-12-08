"""Bavarian antler & brass beer-hall chandelier with 8 candle lanterns."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
BRASS = ("brass", "#D4A446")
LIGHT = ("light", "#FFAA33")

WIDTH = 880
DEPTH = 880
HEIGHT = 640


def build():
    parts = []
    with s3d.facets(8):
        # Central oak hub at z=280..360
        hub = s3d.at(s3d.material(s3d.cylinder("oak_hub", 180, 80), *OAK), z=280)
        # Suspended oak wheel rim at z=320..360 (d=880)
        rim = s3d.at(s3d.material(s3d.tube("oak_wheel_rim", 880, 760, 40), *OAK), z=320)
        parts.extend([hub, rim])

        # 8 radial oak spokes connecting hub to rim at z=320..344
        for i in range(8):
            spoke = s3d.at(
                s3d.material(s3d.box(f"oak_spoke_{i}", 360, 36, 24), *OAK),
                x=220,
                z=320,
                rz=i * 45,
            )
            parts.append(spoke)

        # 8 brass candle lanterns seated on rim at z=360..480 (top at 480)
        for i in range(8):
            import math
            rad = math.radians(i * 45)
            lx = int(round(400 * math.cos(rad)))
            ly = int(round(400 * math.sin(rad)))
            lantern = s3d.at(
                s3d.material(s3d.box(f"brass_lantern_{i}", 64, 64, 80), *BRASS),
                x=lx,
                y=ly,
                z=360,
            )
            flame = s3d.at(
                s3d.material(s3d.box(f"candle_flame_{i}", 36, 36, 40), *LIGHT),
                x=lx,
                y=ly,
                z=440,
            )
            parts.extend([lantern, flame])

        # Suspension rod from z=480 to z=640 (top at 640)
        rod = s3d.at(s3d.material(s3d.cylinder("suspension_rod", 28, 160), *BRASS), z=480)
        parts.append(rod)

    return s3d.assembly("wf_euro_festive_horn_chandelier", *parts)
