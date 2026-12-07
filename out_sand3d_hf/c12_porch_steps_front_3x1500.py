"""C12 3000x1500x1450 mm front porch timber stair apron seated at z=0: 2200 mm wide centered flight of 5 pine treads (150 mm rise x 280 mm going) with birch risers, flanking closed cheek walls, and white birch picket handrails ending in square newel posts."""
import sand3d as s3d

W, D, H = 3000, 1500, 1450
FLIGHT_W = 2200
RISE, GOING, TREAD_T = 150, 280, 50
N = 5
CHEEK_W = 400                       # 2200 + 2*400 = 3000 overall
FRONT_Y = -650                      # front edge of the flight

PINE = ("pine", "#b88c5a")
BIRCH = ("birch", "#f3f0e8")


def rail_z(y):
    """Sloped handrail centreline height at depth y."""
    return 955 + (y + 700) * (1425 - 955) / 1410


def build():
    treads, risers, cheeks = [], [], []
    for i in range(N):
        yc = FRONT_Y + GOING * i + GOING / 2
        treads.append(s3d.material(s3d.at(s3d.box("tread", FLIGHT_W, GOING, TREAD_T),
                                           y=yc, z=RISE * (i + 1) - TREAD_T), *PINE))
        risers.append(s3d.material(s3d.at(s3d.box("riser", FLIGHT_W, 30, 100),
                                           y=FRONT_Y + GOING * i + 27, z=RISE * i), *BIRCH))
        for sx in (-1, 1):
            cheeks.append(s3d.material(
                s3d.at(s3d.box("cheek_wall", CHEEK_W, GOING, RISE * (i + 1) + 100),
                       x=sx * (FLIGHT_W / 2 + CHEEK_W / 2), y=yc, z=0), *PINE))

    rails = []
    for sx in (-1, 1):
        x = sx * (FLIGHT_W / 2 + CHEEK_W / 2)
        # square newel posts: front stands on grade ahead of the cheek, back on the deck-level cheek
        newel_f = s3d.material(s3d.at(s3d.box("newel_post_front", 90, 90, 980),
                                       x=x, y=-695, z=0), *BIRCH)
        cap_f = s3d.material(s3d.at(s3d.box("newel_cap", 120, 120, 40),
                                     x=x, y=-690, z=980), *BIRCH)
        newel_b = s3d.material(s3d.at(s3d.box("newel_post_back", 90, 90, 560),
                                       x=x, y=705, z=850), *BIRCH)
        cap_b = s3d.material(s3d.at(s3d.box("newel_cap", 120, 120, 40),
                                     x=x, y=690, z=1410), *BIRCH)
        # sloped tubular handrail following the stair pitch
        rail = s3d.material(s3d.wire("handrail", [(x, -700, 955), (x, 710, 1425)],
                                     50), *BIRCH)
        # pickets: from cheek step tops up to the rail underside, between the newels
        pickets = []
        for i in range(8):
            y = -570 + i * 163
            j = min(int((y - FRONT_Y) // GOING), N - 1)
            z0 = RISE * (j + 1) + 100
            z1 = rail_z(y) - 25
            pickets.append(s3d.material(
                s3d.at(s3d.box("picket", 30, 30, z1 - z0), x=x, y=y, z=z0), *BIRCH))
        rails += [newel_f, cap_f, newel_b, cap_b, rail, *pickets]
    return s3d.assembly("c12_porch_steps_front_3x1500", *treads, *risers,
                        *cheeks, *rails)
