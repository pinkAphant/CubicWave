"""diner_chrome_stool — Counter stool seated at z=0 (440x440x760mm).

Flared chrome (#d8dde4) floor base disc, central chrome pedestal column, footrest
ring, and cherry-red leather (#b8292f) round seat cushion.
"""
import sand3d as s3d

W, D, H = 440, 440, 760

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 16.0},
    "root_extras": {
        "propRole": "diner_stool",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    # flared chrome floor base disc (z 0..120)
    base = s3d.extrude("body", s3d.polygon(8, 440), 120)
    base = s3d.at(base, z=0)
    base = s3d.material(base, "brushed_steel")

    # central chrome pedestal column (z 120..660)
    pedestal = s3d.extrude("pedestal", s3d.polygon(8, 160), 540)
    pedestal = s3d.at(pedestal, z=120)
    pedestal = s3d.material(pedestal, "brushed_steel")

    # footrest ring (z 660..720)
    footrest = s3d.extrude("footrest", s3d.polygon(8, 320), 60)
    footrest = s3d.at(footrest, z=660)
    footrest = s3d.material(footrest, "brushed_steel")

    # cherry-red leather round seat cushion (z 720..820)
    seat = s3d.extrude("seat_cushion", s3d.polygon(8, 300), 100)
    seat = s3d.at(seat, z=720)
    s3d.material(seat, "leather", color="#b8292f")

    return s3d.assembly("diner_chrome_stool", base, pedestal, footrest, seat)
