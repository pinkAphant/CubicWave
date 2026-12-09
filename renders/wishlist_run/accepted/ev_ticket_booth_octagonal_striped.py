"""Stylized low-poly octagonal striped ticket booth seated at z=0 (1500x1500x2650 mm)."""
import sand3d as s3d

PINE = ("pine", "#C89B62")
RED = ("painted_metal", "#D63228")
CREAM = ("painted_metal", "#F2EDE2")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#9FD2EE")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_base", 1480, 120), *PINE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_body", 1360, 1980), *PINE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_fascia", 1440, 260), *RED), z=2100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_cornice", 1500, 90), *CREAM), z=2360))
        parts.append(s3d.at(s3d.material(s3d.cone("oct_roof", 1500, 200, d2=200), *RED), z=2450))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_finial", 60, 120), *BRASS), z=2640))
    # brass ticket window bars on the front (-Y)
    for i, bx in enumerate((-180, -60, 60, 180)):
        parts.append(s3d.at(s3d.material(s3d.box(f"win_bar_{i}", 20, 20, 500), *BRASS), x=bx, y=-685, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("win_sill", 520, 60, 40), *BRASS), y=-680, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("win_glass", 480, 16, 460), *GLASS), y=-660, z=1300))
    # striped fascia panels around the drum
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{i}", 200, 30, 240), *(RED if i % 2 == 0 else CREAM)),
                            x=0, y=-690, z=2110, rz=i * 45))
    return s3d.assembly("ev_ticket_booth_octagonal_striped", *parts)
