"""sf_hangar_gantry — 6000 x 1200 x 3600 mm overhead maintenance gantry arch.

Two steel legs (600 x 1200 x 3000 at x = +-2700, floor z 0) stopping
cleanly under a yellow top beam (6000 x 1200 x 600, z 3000..3600) form the arch. A dark hoist rail
(2400 x 300 x 300, z 2700..3000) runs under the beam centre with a trolley
block and hook stem. Steel ladders with orange rungs climb both legs' inner
faces from the floor to the beam.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
YELLOW = ("painted_metal", "#E8C21A")
DARK = ("painted_metal", "#2E3238")
ORANGE = ("painted_metal", "#D85A2A")


def ladder(name_prefix, x, rails_len=3000):
    """Ladder on a vertical plane facing +/-X: rails at y = +-450, rungs."""
    rails = None
    for k, sy in enumerate((1, -1)):
        rail = s3d.box(f"{name_prefix}_rail_{k}", 100, 100, rails_len)
        rail = s3d.at(rail, x=x, y=450 * sy, z=0)
        rails = rail if rails is None else s3d.join(rails, rail)
    rungs = None
    for k in range(10):
        rung = s3d.box(f"{name_prefix}_rung_{k}", 100, 800, 40)
        rung = s3d.at(rung, x=x, z=280 + 280 * k)
        rungs = rung if rungs is None else s3d.join(rungs, rung)
    return rails, rungs


def build():
    parts = []

    # Legs.
    legs = None
    for k, sx in enumerate((1, -1)):
        leg = s3d.box(f"gantry_leg_{k}", 600, 1200, 3000)
        leg = s3d.at(leg, x=2700 * sx, z=0)
        legs = leg if legs is None else s3d.join(legs, leg)
    parts.append(s3d.material(legs, *STEEL))

    # Top beam.
    beam = s3d.at(s3d.box("gantry_beam", 6000, 1200, 600), z=3000)
    parts.append(s3d.material(beam, *YELLOW))

    # Hoist rail, trolley and hook stem, centre under the beam.
    rail = s3d.at(s3d.box("hoist_rail", 2400, 300, 300), z=2700)
    trolley = s3d.at(s3d.box("hoist_trolley", 400, 400, 400), z=2300)
    stem = s3d.at(s3d.box("hoist_stem", 120, 120, 300), z=2000)
    hook = s3d.at(s3d.box("hoist_hook", 260, 60, 80), z=1960)
    hoist = s3d.join(rail, trolley)
    hoist = s3d.join(hoist, stem)
    hoist = s3d.join(hoist, hook)
    parts.append(s3d.material(hoist, *DARK))

    # Ladders up both legs' inner faces.
    for side, sx in (("left", 1), ("right", -1)):
        rails, rungs = ladder(f"ladder_{side}", 2350 * sx)
        parts.append(s3d.material(rails, *STEEL))
        parts.append(s3d.material(rungs, *ORANGE))

    return s3d.assembly("sf_hangar_gantry", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_hangar_gantry.glb")
