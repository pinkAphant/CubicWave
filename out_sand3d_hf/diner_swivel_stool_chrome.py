"""Classic chrome diner counter swivel stool with foot ring and crimson vinyl cushion."""
import math
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")
CRIMSON = ("leather", "#C8282B")
PIPING = ("leather", "#F4F2EC")
RUBBER = ("rubber", "#1C1E22")

W, D, H = 420, 420, 760


def build():
    parts = []
    # Four splayed chrome tubular legs (420 x 420 footprint at z=0) + torus foot ring at z=260
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("swivel_pedestal_hub", 150, 64), *CHROME), z=590)
        parts.append(hub)

        leg_r = 276
        for idx, deg in enumerate((45, 135, 225, 315)):
            rad = math.radians(deg)
            fx = round(leg_r * math.cos(rad))
            fy = round(leg_r * math.sin(rad))
            foot = s3d.at(s3d.material(s3d.cylinder(f"stool_foot_{idx+1}", 28, 16), *RUBBER), x=fx, y=fy, z=0)
            dx, dy, dz = -fx * 0.78, -fy * 0.78, 610
            length = round(math.hypot(math.hypot(dx, dy), dz)) + 12
            yaw = round(math.degrees(math.atan2(dy, dx)), 2)
            pitch = round(math.degrees(math.atan2(math.hypot(dx, dy), dz)), 2)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"stool_leg_{idx+1}", 22, length), *CHROME),
                x=fx, y=fy, z=10, ry=pitch, rz=yaw,
            )
            parts.extend([foot, leg])

    with s3d.facets(14):
        foot_ring = s3d.at(s3d.material(s3d.torus("chrome_foot_ring", 376, 18), *CHROME), z=260)
        parts.append(foot_ring)

        # Plump circular crimson leather ribbed vinyl cushion (d=380, h=110 mm, facets(14)) + white piping band
        cushion = s3d.at(
            s3d.material(s3d.cylinder("crimson_vinyl_cushion", 380, 110), *CRIMSON),
            z=650,
        )
        piping = s3d.at(
            s3d.material(s3d.cylinder("white_piping_band", 388, 16), *PIPING),
            z=662,
        )
        seat_group = s3d.group("swivel_seat_group", cushion, piping)

    swivel_joint = s3d.joint(
        "stool_swivel",
        seat_group,
        on=s3d.bbox(hub, "+Z"),
        kind="revolute",
        axis="Z",
        range=(-180, 180),
    )
    parts.append(swivel_joint)

    return s3d.assembly("diner_swivel_stool_chrome", *parts)
