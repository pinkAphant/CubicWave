"""Four AA alkaline batteries on a printed retail backing card."""
import sand3d as s3d

WIDTH = 92
DEPTH = 18
HEIGHT = 114
CARD_T = 8
CELL_D = 14
CELL_L = 50
CAP_H = 10

CARD = ("plastic", "#E8C438")
STEEL = ("steel", "#2B2E34")
COPPER = ("copper", "#C87432")


def build():
    parts = [s3d.at(s3d.material(s3d.box("printed_backing_card", WIDTH, CARD_T, HEIGHT), *CARD), y=4, z=0)]
    for index, x in enumerate((-24, -8, 8, 24), 1):
        with s3d.facets(14):
            body = s3d.at(s3d.material(s3d.cylinder(f"aa_{index}_steel_body", CELL_D, CELL_L), *STEEL), x=x, y=-1, z=0)
        cap = s3d.at(s3d.material(s3d.box(f"aa_{index}_copper_cap", CAP_H, CAP_H, CAP_H), *COPPER), x=x, y=-1, z=50)
        parts.extend([body, cap])
    return s3d.assembly("battery_aa_4pack_blister", *parts)
