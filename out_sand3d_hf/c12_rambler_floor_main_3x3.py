"""C12 3000x3000x200 mm main-storey residential timber floor cassette seated at z=0.

Lower 165 mm `pine` (#b89362) structural joist deck (with white `ceramic` #f0eee8
ceiling soffit underside for basement/lower rooms) topped by 35 mm warm honey
`oak` (#be8f58) strip flooring with clean C12 perimeter edges.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 200
CH = 15
OAK = ("oak", "#be8f58")
PINE = ("pine", "#b89362")
SOFFIT = ("ceramic", "#f0eee8")


def build():
    deck = s3d.material(s3d.box("floor_deck", W, D, 165), *PINE)
    s3d.chamfer(deck, CH, "top side")
    soffit = s3d.material(s3d.at(s3d.box("soffit", W, D, 35), z=165), *SOFFIT)
    floor = s3d.material(s3d.at(s3d.box("floor", W, D, 35), z=195), *OAK)
    return s3d.assembly("c12_rambler_floor_main_3x3", deck, soffit, floor)
