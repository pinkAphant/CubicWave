"""Transit plaza fare-tap bollard seated at z=0 (320x320x1120mm).

Brushed_steel octagonal pedestal (320 x 320 x 840) with a 120 mm chamfered top
cap and a 12 mm recessed black plastic reader bezel angled 20 degrees down from the
cap's top face (y -164, z 840) — so the bezel reads 160 mm deep into the cap's
top, flush with the cap's bottom face. The glowing emerald light tap ring (100
mm bore, 140 mm rim, y -144, z 840) is its own part, so its glow renders as a
separate emission layer. The anchored base flange (360 x 360 x 40, y 0, z 0) is
its own part, so the pedestal moves on its own named root frame.
"""
import math

import sand3d as s3d

STEEL = ("brushed_steel", "#DCE2DD")
BEZEL = ("plastic", "#1C1E21")
GLASS = ("light", "#59C173")

OUTER, INNER, THICK = 700.0, 560.0, 60
RIM = 120.0


def build():
    pedestal = s3d.material(s3d.extrude("fare_pedestal", s3d.polygon(8, 320), 840),
                            *STEEL)
    pedestal = s3d.chamfer(pedestal, 20, "top side")
    pedestal = s3d.at(pedestal, y=0, z=0)
    cap = s3d.material(s3d.at(s3d.extrude("cap", s3d.polygon(8, 320), 120),
                               y=-100, z=840), *STEEL)
    bezel = s3d.material(s3d.at(s3d.extrude("reader_bezel", s3d.polygon(8, 120), 160),
                                ry=20, y=-164, z=840), *BEZEL)
    tap = s3d.material(s3d.at(s3d.extrude("fare_ring", s3d.polygon(8, 140), 100),
                               ry=20, y=-144, z=840), *GLASS, emission=1.2)
    flange = s3d.material(s3d.at(s3d.box("fare_flange", 360, 360, 40), y=0, z=0),
                          *STEEL)

    return s3d.assembly("transit_fare_bollard", pedestal, cap, bezel, tap, flange)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/transit_fare_bollard.glb")
