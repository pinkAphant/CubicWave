"""Classic torchiere uplight floor lamp (320x320x1820 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#464B52")
GLASS = ("glass", "#F2EFE6")
BULB = ("light", "#FFE4B0")


def build():
    parts = []
    with s3d.facets(14):
        base = s3d.at(s3d.material(s3d.cylinder("stepped_base", 320, 25), *STEEL), z=0)
        base2 = s3d.at(s3d.material(s3d.cylinder("base_step", 240, 20), *STEEL), z=20)
    with s3d.facets(10):
        pole = s3d.at(s3d.material(s3d.cylinder("lamp_pole", 26, 1625), *STEEL), z=40)
    parts += [base, base2, pole]
    # Mid-pole rotary dimmer collar at z=1150
    with s3d.facets(12):
        collar = s3d.at(s3d.material(s3d.cylinder("dimmer_collar", 52, 46), *STEEL), z=1150)
        knob = s3d.at(s3d.material(s3d.cylinder("dimmer_knob", 20, 26), *STEEL), x=34, z=1160, rz=90)
    parts += [collar, knob]
    # Shade holder socket reaching up into the bowl
    with s3d.facets(10):
        socket = s3d.at(s3d.material(s3d.cylinder("shade_socket", 100, 80), *STEEL), z=1630)
    parts.append(socket)
    # Inverted frosted glass cone bowl shade d1=90 d2=320 h=160 at z=1660..1820
    prof = s3d.poly([(45, 0), (160, 160), (140, 160), (30, 0)])
    with s3d.facets(12):
        shade = s3d.material(s3d.revolve("frosted_bowl_shade", prof), *GLASS)
    shade = s3d.at(shade, z=1660)
    parts.append(shade)
    with s3d.facets(8):
        bulb = s3d.material(s3d.sphere("warm_bulb", 80), *BULB)
    bulb = s3d.at(bulb, z=1700)
    parts.append(bulb)
    return s3d.assembly("floor_lamp_torchiere_steel", *parts)
