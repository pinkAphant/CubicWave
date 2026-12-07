"""C12 3000x3000x1400 mm center-hubba launch bank seated at z=0: 200 mm concrete slab rising as a 26-degree smooth bank to z=1050, split down x=0 by a projecting 460 mm wide sloped hubba ledge climbing to z=1400 edged on both corners with brushed-steel grind iron."""
import sand3d as s3d

W, D = 3000, 3000
BASE_H = 200
BANK_TOP = 1050
HUBBA_TOP = 1360
CAP_TOP = 1400
CONC = ("concrete", "#d6d2c6")
HUBBA = ("concrete", "#c4c0b5")
IRON = ("brushed_steel", "#b5bcc4")


def build():
    # slab + 26-degree bank as one poured solid (bank tops out at y=+300);
    # profile coords are absolute (depth -> Y, height -> Z), extrusion spans x 0..width
    base = s3d.material(s3d.extrude("hubba_base_bank", s3d.poly([
        (-1500, 0), (1500, 0), (1500, BASE_H), (300, BASE_H),
        (300, BANK_TOP), (-1500, BASE_H),
    ]), W), *CONC)
    base = s3d.at(base, rx=90, rz=90, x=-1500)
    parts = [base]
    # projecting hubba ledge riding the bank slope, climbing to z=1360 at y=+300
    ledge = s3d.material(s3d.extrude("hubba_ledge", s3d.poly([
        (-1500, BASE_H), (300, BANK_TOP), (300, HUBBA_TOP), (-1500, BASE_H + 60),
    ]), 460), *HUBBA)
    ledge = s3d.at(ledge, rx=90, rz=90, x=-230)
    parts.append(ledge)
    # brushed-steel grind iron capping both hubba top corners (bites 20 mm into the ledge)
    for nm, xc in (("hubba_iron_l", -205), ("hubba_iron_r", 205)):
        cap = s3d.material(s3d.extrude(nm, s3d.poly([
            (-1490, BASE_H + 40), (290, HUBBA_TOP - 26), (290, CAP_TOP), (-1490, BASE_H + 100),
        ]), 40), *IRON)
        cap = s3d.at(cap, rx=90, rz=90, x=xc - 20)
        parts.append(cap)
    return s3d.assembly("c12_skate_hubba_bank_3x3", *parts)
