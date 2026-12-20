"""Simple wooden bar stool seated at z=0: oak round seat, four straight legs, footrest ring."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
SEAT_H = 750
SEAT_D = 360
SEAT_T = 40


def build():
    parts = []
    with s3d.facets(12):
        seat = s3d.at(s3d.material(s3d.cylinder("oak_seat", SEAT_D, SEAT_T), *OAK), z=SEAT_H - SEAT_T)
        parts.append(seat)
    for i, (x, y) in enumerate(((-105, -105), (105, -105), (-105, 105), (105, 105))):
        leg = s3d.at(s3d.material(s3d.box(f"leg_{i}", 40, 40, SEAT_H - SEAT_T), *OAK), x=x, y=y, z=0)
        parts.append(leg)
    # footrest ring of rails at z=200
    for i, (x, y, w, d) in enumerate(((-105, 0, 30, 180), (105, 0, 30, 180), (0, -105, 180, 30), (0, 105, 180, 30))):
        rail = s3d.at(s3d.material(s3d.box(f"footrest_rail_{i}", w, d, 40), *OAK), x=x, y=y, z=200)
        parts.append(rail)
    return s3d.assembly("app_c5b2753d", *parts)
