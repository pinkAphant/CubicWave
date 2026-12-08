"""bath_scale_glass_digital — 305x305x26 mm sleek square tempered-glass digital bathroom scale.

`glass` #DCEEF5 top plate over `brushed_steel` #9AA2AC corner sensor pads with a
`light` #48C8FF LED readout, seated flush at z=0.
"""
import sand3d as s3d

W, D, H = 305, 305, 26
GLASS = ("glass", "#DCEEF5")
STEEL = ("brushed_steel", "#9AA2AC")
LED = ("light", "#48C8FF")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 2.4},
    "root_extras": {"propRole": "bathroom_scale", "socketType": "floor", "contactDots": []},
}


def build():
    body = s3d.at(s3d.material(s3d.box("body", W, D, 14), *GLASS), z=0)
    body = s3d.chamfer(body, 6, edges="all")

    # brushed-steel corner sensor pads (20x20x10) embedded into the glass top
    pads = []
    for i, (px, py) in enumerate(((-120, -120), (120, -120), (-120, 120), (120, 120))):
        pad = s3d.material(s3d.box(f"sensor_pad_{i}", 20, 20, 10), *STEEL)
        pad = s3d.at(pad, x=px, y=py, z=14)
        pads.append(pad)

    # LED readout bar on the glass top
    readout = s3d.at(s3d.material(s3d.box("led_readout", 120, 40, 12), *LED), z=14)

    return s3d.assembly("bath_scale_glass_digital", body, *pads, readout)
