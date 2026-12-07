"""Mid-century modern starburst wall clock."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#6A4326")
BRASS = ("brass", "#D8AB4E")
WHITE = ("plastic", "#F4F1E8")


def _rotated_ray_poly(angle_deg, r_in, r_out, w_in, w_out):
    rad = math.radians(angle_deg)
    ux, uz = math.sin(rad), math.cos(rad)
    px, pz = math.cos(rad), -math.sin(rad)
    pts = [
        (round(r_in * ux - (w_in / 2) * px), 260 + round(r_in * uz - (w_in / 2) * pz)),
        (round(r_in * ux + (w_in / 2) * px), 260 + round(r_in * uz + (w_in / 2) * pz)),
        (round(r_out * ux + (w_out / 2) * px), 260 + round(r_out * uz + (w_out / 2) * pz)),
        (round(r_out * ux - (w_out / 2) * px), 260 + round(r_out * uz - (w_out / 2) * pz)),
    ]
    return s3d.poly(pts)


def build():
    # Central walnut dial hub (200 mm dia x 36 mm) centered at z=260, y=0 (y=-18..+18)
    with s3d.facets(16):
        hub = s3d.at(
            s3d.material(s3d.cylinder("dial_hub", 200, 36), *WALNUT),
            y=18,
            z=260,
            rx=90,
        )

    # White raised hands + brass center cap on -Y front face (y=-34..-18 -> total Y = 52 mm)
    hour_hand = s3d.at(
        s3d.material(s3d.box("hour_hand", 12, 10, 62), *WHITE),
        x=-18,
        y=-20,
        z=256,
        ry=-45,
    )
    minute_hand = s3d.at(
        s3d.material(s3d.box("minute_hand", 10, 10, 86), *WHITE),
        x=20,
        y=-22,
        z=256,
        ry=35,
    )
    with s3d.facets(8):
        cap = s3d.at(
            s3d.material(s3d.cylinder("center_cap", 24, 16), *BRASS),
            y=-18,
            z=260,
            rx=90,
        )

    # 12 alternating long tapered brass sun rays (r=260) and shorter walnut-ball spokes (ball at r=247 -> 520x520)
    rays = []
    for i in range(12):
        angle_deg = i * 30
        if i % 2 == 0:
            poly = _rotated_ray_poly(angle_deg, 92, 260, 16, 6)
            ray = s3d.at(
                s3d.material(s3d.extrude(f"sun_ray_{i}", poly, 12), *BRASS),
                y=6,
                rx=90,
            )
            rays.append(ray)
        else:
            poly = _rotated_ray_poly(angle_deg, 92, 240, 10, 10)
            spoke = s3d.at(
                s3d.material(s3d.extrude(f"spoke_{i}", poly, 10), *BRASS),
                y=5,
                rx=90,
            )
            rad = math.radians(angle_deg)
            with s3d.facets(6):
                ball = s3d.at(
                    s3d.material(s3d.sphere(f"walnut_ball_{i}", 26), *WALNUT),
                    x=round(247 * math.sin(rad)),
                    y=0,
                    z=round(260 + 247 * math.cos(rad) - 13),
                )
            rays.extend([spoke, ball])

    return s3d.assembly(
        "decor_wall_clock_sunburst",
        hub,
        hour_hand,
        minute_hand,
        cap,
        *rays,
    )
