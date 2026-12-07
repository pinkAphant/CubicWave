"""C12 L-shaped stairs: 3000 x 3000 x 3000, 15 treads x 200 mm rise.

Two flights around a corner landing on the 3000 mm bay: five treads climb
+X to the 1000 mm landing, ten climb +Y to the full 3000 mm rise. Every tread
run is its own part, so each ships its own box collider (compound tread
colliders); treads are solid to the floor, noses chamfered, three anti-slip
scores cut across each going.
"""
import sand3d as s3d

RISE, GOING, BAY = 200, 200, 3000
FLIGHT_W = 1000
CONCRETE = ("concrete", "#8a8578")


def scored(part, top, tools):
    """Chamfer the tread crown and cut three anti-slip scores across it."""
    s3d.chamfer(part, 15, "top side")
    return s3d.cut(part, *tools)


def build():
    parts = []
    # flight A: five treads along +X on the south strip, solid to the floor
    for k in range(1, 6):
        x0 = -BAY / 2 + (k - 1) * GOING
        t = s3d.material(s3d.at(s3d.box(f"tread_a{k}", GOING, FLIGHT_W, k * RISE),
                                x=x0 + GOING / 2, y=-1000), *CONCRETE)
        scores = [s3d.at(s3d.box("score", 16, FLIGHT_W + 10, 14),
                         x=x0 + off, y=-1000, z=k * RISE - 10)
                  for off in (60, 100, 140)]
        parts.append(scored(t, k * RISE, scores))
    # corner landing at the full flight-A rise
    landing = s3d.material(s3d.at(s3d.box("landing", 1000, 1000, 5 * RISE),
                                  x=0, y=-1000), *CONCRETE)
    scores = [s3d.at(s3d.box("score", 16, FLIGHT_W + 10, 14),
                     x=x, y=-1000, z=5 * RISE - 10) for x in (-300, -100, 100, 300)]
    parts.append(scored(landing, 5 * RISE, scores))
    # flight B: ten treads along +Y on the east strip, solid to the floor
    for m in range(1, 11):
        y0 = -FLIGHT_W / 2 + (m - 1) * GOING
        t = s3d.material(s3d.at(s3d.box(f"tread_b{m}", FLIGHT_W, GOING, 5 * RISE + m * RISE),
                                x=1000, y=y0 + GOING / 2), *CONCRETE)
        scores = [s3d.at(s3d.box("score", FLIGHT_W + 10, 16, 14),
                         x=1000, y=y0 + off, z=5 * RISE + m * RISE - 10)
                  for off in (60, 100, 140)]
        parts.append(scored(t, 5 * RISE + m * RISE, scores))
    return s3d.assembly("stairs_l_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/stairs_3x3.glb")
