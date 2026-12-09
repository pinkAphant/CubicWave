"""Chrome-faced restroom mechanical twin-column dispenser."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A2A8AE")
CHROME = ("chrome", "#CFD6DC")
DARK = ("painted_metal", "#22252A")

W, D, H = 380, 180, 620


def build():
    parts = []
    # Thin-wall brushed steel cabinet (open front cavity)
    outer = s3d.at(s3d.material(s3d.box("disp_cabinet", W, D, H), *STEEL), z=0)
    cavity = s3d.at(s3d.box("disp_cavity", W - 24, D - 20, H - 24), x=0, y=-16, z=12)
    parts.append(s3d.cut(outer, cavity))

    # Twin rotary chrome coin knobs on front face
    with s3d.facets(10):
        for kx in (-95, 95):
            knob = s3d.at(s3d.material(s3d.cylinder(f"coin_knob_{kx}", 44, 24), *CHROME), x=kx, y=-D // 2 + 4, z=420, rx=90)
            parts.append(knob)

    # Recessed lower drop bin
    bin_tray = s3d.at(s3d.material(s3d.box("drop_bin", W - 48, 110, 140), *DARK), x=0, y=-20, z=24)
    parts.append(bin_tray)

    return s3d.assembly("vending_restroom_mechanical", *parts)
