"""mod_trucker_mudflaps_pair — 620x80x680 mm pair of heavy rubber trucker mudflaps.

Two `rubber` (#1e2024) hanging flaps with `chrome` (#cfd6dc) bottom weight
plates (`s3d.facets(8)`), seated at z=0.
"""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")

FLAP_W = 300
FLAP_H = 620
FLAP_T = 24
PLATE_W = 280
PLATE_H = 60
PLATE_T = 32


def build():
    parts = []
    for i, xc in enumerate((-160, 160)):
        flap = s3d.material(
            s3d.at(s3d.box(f"mudflap_{i}", FLAP_W, FLAP_T, FLAP_H), x=xc, z=0),
            *RUBBER,
        )
        plate = s3d.material(
            s3d.at(s3d.box(f"weight_plate_{i}", PLATE_W, PLATE_T, PLATE_H),
                   x=xc, y=-(PLATE_T - FLAP_T) / 2, z=0),
            *CHROME,
        )
        parts += [flap, plate]
    return s3d.assembly("mod_trucker_mudflaps_pair", *parts)
