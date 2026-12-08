"""Retro diner glass cylindrical straw dispenser with chrome lift-knob lid and fanned straws."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
CHROME = ("chrome", "#c4ccd4")
RED = ("plastic", "#ff4238")
WHITE = ("plastic", "#f4f4f0")


def build():
    with s3d.facets(12):
        # Chrome base ring seated at z=0
        base_ring = s3d.at(
            s3d.material(s3d.tube("chrome_base_ring", 104, 88, 14), *CHROME),
            z=0,
        )
        # Hollow glass cylinder body (z=14..214)
        glass_body = s3d.at(
            s3d.material(s3d.tube("glass_dispenser_body", 96, 84, 200), *GLASS),
            z=14,
        )
        # Chrome lid dome + lift knob (z=214..268)
        lid = s3d.at(
            s3d.material(s3d.cylinder("chrome_lid", 100, 16), *CHROME),
            z=214,
        )
        knob = s3d.at(
            s3d.material(s3d.cylinder("chrome_lift_knob", 28, 38), *CHROME),
            z=230,
        )

    # Fanned red & white straws inside the glass tube
    straws = []
    with s3d.facets(4):
        for i in range(6):
            sx = -18 + i * 7
            sy = -10 + (i % 3) * 10
            mat = RED if i % 2 == 0 else WHITE
            straw = s3d.at(
                s3d.material(s3d.cylinder(f"straw_{i}", 10, 240), *mat),
                x=sx,
                y=sy,
                z=24,
                rx=4 if i % 2 == 0 else -4,
                ry=4 if i < 3 else -4,
            )
            straws.append(straw)

    return s3d.assembly("bar_straw_dispenser", base_ring, glass_body, lid, knob, *straws)
