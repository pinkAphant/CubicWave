"""sf_fuel_tank — 2400 x 1200 x 1800 mm horizontal pressurized hangar fuel tank.

Faceted 12-gon barrel (d 1160, x -1200..1200, axis along X, centre z 1000)
on twin steel saddle cradles (200 x 1300 x 400, z 0..400, top plate 240 x
1300 x 40 under the barrel). Safety-orange stripe ring (12-gon d 1200, len
120) at the barrel centre sets the overall Y span. Top valve manifold at
z 1600..1800: manifold block 300 x 300 x 100, valve stem d 80 x 100 reaching
exactly z 1800, and two side pipe stubs. ONE static part per colour group.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
DARK = ("painted_metal", "#2E3238")
TANK = ("painted_metal", "#7A8288")
ORANGE = ("painted_metal", "#D85A2A")
YELLOW = ("painted_metal", "#E8C21A")


def build():
    parts = []

    # Barrel: 12-gon d 1160 extruded 2400 along X via ry=90, centre z 1000.
    barrel = s3d.at(s3d.extrude("tank_barrel", s3d.polygon(12, 1160), 2400),
                    ry=90, x=-1200, y=0, z=1000)
    parts.append(s3d.material(barrel, *TANK))

    # Safety-orange centre stripe ring, d 1200 -> overall Y span.
    stripe = s3d.at(s3d.extrude("tank_stripe", s3d.polygon(12, 1200), 120),
                    ry=90, x=-60, y=0, z=1000)
    parts.append(s3d.material(stripe, *ORANGE))

    # Twin saddle cradles: legs stopping cleanly under the barrel bottom,
    # with a 40 mm top plate whose top face contacts the curved barrel.
    for k, sx in enumerate((1, -1)):
        leg = s3d.at(s3d.box(f"saddle_leg_{k}", 200, 1200, 360),
                     x=800 * sx, z=0)
        cap = s3d.at(s3d.box(f"saddle_cap_{k}", 240, 1200, 40),
                     x=800 * sx, z=360)
        unit = s3d.join(leg, cap)
        parts.append(s3d.material(unit, *STEEL))

    # Top valve manifold, z 1600..1800.
    block = s3d.at(s3d.box("manifold_block", 300, 300, 100), z=1600)
    stem = s3d.at(s3d.cylinder("manifold_stem", 80, 100), z=1700)
    wheel = s3d.at(s3d.box("manifold_wheel", 200, 40, 40), z=1760)
    stub_l = s3d.at(s3d.extrude("manifold_stub_l", s3d.polygon(12, 160), 300),
                    ry=90, x=-500, y=0, z=1640)
    stub_r = s3d.at(s3d.extrude("manifold_stub_r", s3d.polygon(12, 160), 300),
                    ry=90, x=200, y=0, z=1640)
    manifold = s3d.join(block, stem, wheel, stub_l, stub_r)
    parts.append(s3d.material(manifold, *DARK))

    # Small yellow level gauge on the manifold block front face.
    gauge = s3d.at(s3d.box("level_gauge", 60, 20, 80), x=0, y=160, z=1610)
    parts.append(s3d.material(gauge, *YELLOW))

    return s3d.assembly("sf_fuel_tank", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_fuel_tank.glb")
