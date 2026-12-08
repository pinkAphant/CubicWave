import sand3d as s3d

FABRIC = ("fabric", "#424852")
ALUMINIUM = ("aluminium", "#9AA2AC")

LENGTH = 124
WIDTH = 20
HEIGHT = 14


def build():
    cable = s3d.material(s3d.wire("braided_fabric_otg_cable", [(-34, 0, 7), (34, 0, 7)], 10), *FABRIC)
    usb_c_barrel = s3d.at(s3d.material(s3d.box("usb_c_machined_barrel", 16, 20, 14), *ALUMINIUM), x=-42, z=0)
    usb_a_barrel = s3d.at(s3d.material(s3d.box("usb_a_machined_barrel", 16, 20, 14), *ALUMINIUM), x=42, z=0)
    usb_c_tip = s3d.at(s3d.material(s3d.box("usb_c_oval_tip", 12, 10, 10), *ALUMINIUM), x=-56, z=2)
    usb_a_tip = s3d.at(s3d.material(s3d.box("usb_a_rectangular_tip", 12, 12, 10), *ALUMINIUM), x=56, z=2)
    return s3d.assembly("otg_braided_adapter", cable, usb_c_barrel, usb_a_barrel, usb_c_tip, usb_a_tip)
