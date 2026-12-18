"""mod_trucker_mudflaps_pair — 620x80x680 mm pair of heavy rubber trucker mudflaps.

Two `rubber` (#1e2024) hanging flaps with `chrome` (#cfd6dc) bottom weight plates
(`s3d.facets(8)`).
"""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")

FLAP = 280
FLAP_H = 640
T = 16
GAP = 60


def flap(name, xc):
    body = s3d.material(s3d.box(name, FLAP, T, FLAP_H), *RUBBER)
    return s3d.at(body, x=xc, z=0)


def weight_plate(name, xc):
    with s3d.facets(8):
        plate = s3d.material(s3d.cylinder(name, 40, FLAP - 20), *CHROME)
    return s3d.at(plate, ry=90, x=xc - (FLAP - 20) // 2, y=-20, z=20)


def build():
    parts = []
    for i, xc in enumerate((-(FLAP + GAP / 2), FLAP + GAP / 2)):
        parts.append(flap(f"mudflap_{i}", xc))
        parts.append(weight_plate(f"weight_plate_{i}", xc))
    return s3d.assembly("mod_trucker_mudflaps_pair", *parts)
