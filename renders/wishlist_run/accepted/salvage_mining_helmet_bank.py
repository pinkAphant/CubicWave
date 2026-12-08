"""salvage_mining_helmet_bank — 880x280x740 mm 6-bay mine-lamp battery charging rack."""
import sand3d as s3d

STEEL = ("painted_metal", "#45494E")
CRADLE = ("plastic", "#24262A")
LED = ("light", "#44DD66")
LAMP = ("plastic", "#D4A624")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    # wall-mounted steel shelf with back plate and side cheeks
    p.append(_b("shelf_deck", 880, 280, 40, STEEL, z=0))
    p.append(_b("back_plate", 880, 30, 700, STEEL, y=125, z=40))
    p.append(_b("side_cheek_l", 30, 250, 200, STEEL, x=-425, y=0, z=40))
    p.append(_b("side_cheek_r", 30, 250, 200, STEEL, x=425, y=0, z=40))
    # six angled battery cradles with charge LEDs
    for i in range(6):
        x = -325 + i * 130
        p.append(_b(f"cradle_{i}", 100, 120, 90, CRADLE,
                    x=x, y=-20, z=40, rx=-12))
        p.append(_b(f"charge_led_{i}", 24, 16, 24, LED,
                    x=x, y=-85, z=100))
    # two docked lamp heads on the shelf front
    with s3d.facets(12):
        for i, x in enumerate((-200, 200)):
            p.append(s3d.at(s3d.material(s3d.cylinder(f"lamp_head_{i}", 110, 90), *LAMP),
                            x=x, y=-60, z=40))
    return s3d.assembly("salvage_mining_helmet_bank", *p)
