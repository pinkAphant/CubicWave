"""Coiled USB charging cable loop with molded plugs and velcro strap (130x110x28 mm)."""
import sand3d as s3d

CABLE = ("rubber", "#F2F2EE")
PLUG = ("plastic", "#E6E8EC")
STRAP = ("fabric", "#22252A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("coil_1", 105, 8), *CABLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("coil_2", 96, 8), *CABLE), z=7))
        parts.append(s3d.at(s3d.material(s3d.torus("coil_3", 100, 8), *CABLE), z=14))
    parts.append(s3d.at(s3d.material(s3d.box("velcro_wrap", 24, 20, 26), *STRAP), y=-48, z=0))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("usb_plug_a", 28, 14, 10), *PLUG), 2), x=56, y=-20, z=2, rz=-20))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("usb_plug_c", 22, 11, 8), *PLUG), 2), x=58, y=22, z=2, rz=15))
    return s3d.assembly("junk_cable_spool_tangled", *parts)
