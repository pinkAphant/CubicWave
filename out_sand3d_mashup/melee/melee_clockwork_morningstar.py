"""Clockwork Morningstar (1H Mashup) — steampunk brass-and-steel flanged mace with interlocking toothed gear rings, brass knuckle-bow, and crown spike, ~860 mm tall, seated at z=0."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
COPPER = ("copper", "#B96C3E")
STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3B4450")
LEATHER = ("leather", "#4D2F20")


def build():
    parts = []
    # Ornate brass pommel bulb seated at z=0
    with s3d.facets(10):
        pommel = s3d.material(s3d.sphere("clockwork_pommel", 48.0), *BRASS)
        parts.append(s3d.at(pommel, z=24.0))

    with s3d.facets(12):
        # Leather-wrapped grip (190 mm)
        z_grip = 44.0
        grip = s3d.material(s3d.cone("grip_core", 42.0, 190.0, d2=38.0), *LEATHER)
        parts.append(s3d.at(grip, z=z_grip))
        for i in range(6):
            band = s3d.material(s3d.cylinder(f"brass_grip_ring_{i}", 44.0, 8.0), *BRASS)
            parts.append(s3d.at(band, z=z_grip + 18.0 + i * 29.0))

        # Brass disk guard + D-shaped knuckle bow
        z_guard = z_grip + 190.0
        guard_disk = s3d.material(s3d.cylinder("brass_guard_disk", 88.0, 16.0), *BRASS)
        parts.append(s3d.at(guard_disk, z=z_guard))

        bow_pts = [
            (0.0, 38.0, z_guard + 6.0),
            (0.0, 74.0, z_guard - 32.0),
            (0.0, 78.0, z_grip + 95.0),
            (0.0, 66.0, z_grip + 18.0),
            (0.0, 20.0, 28.0),
        ]
        knuckle_bow = s3d.material(
            s3d.sweep("brass_knuckle_bow", s3d.circle(14.0), s3d.spline(bow_pts)),
            *BRASS,
        )
        parts.append(knuckle_bow)

        # Copper-banded steel shaft (360 mm)
        z_shaft = z_guard + 14.0
        shaft = s3d.material(s3d.cylinder("mace_shaft", 34.0, 360.0), *DARK_STEEL)
        parts.append(s3d.at(shaft, z=z_shaft))

        for i in range(3):
            ring = s3d.material(s3d.cylinder(f"copper_shaft_collar_{i}", 42.0, 14.0), *COPPER)
            parts.append(s3d.at(ring, z=z_shaft + 70.0 + i * 100.0))

    # Clockwork head core sphere
    z_center = z_shaft + 360.0 + 78.0
    with s3d.facets(12):
        core = s3d.material(s3d.sphere("clockwork_mace_core", 156.0), *DARK_STEEL)
        parts.append(s3d.at(core, z=z_center))

    # Three orthogonal interlocking toothed brass gears wrapping the mace head
    gear_xy = s3d.material(s3d.gear("clockwork_gear_xy", teeth=12, module=16.0, width=22.0, bore=110.0), *BRASS)
    parts.append(s3d.at(gear_xy, z=z_center - 11.0))

    gear_xz = s3d.material(s3d.gear("clockwork_gear_xz", teeth=12, module=16.0, width=22.0, bore=110.0), *COPPER)
    parts.append(s3d.at(gear_xz, y=-11.0, z=z_center, rx=90.0))

    gear_yz = s3d.material(s3d.gear("clockwork_gear_yz", teeth=12, module=16.0, width=22.0, bore=110.0), *BRASS)
    parts.append(s3d.at(gear_yz, x=-11.0, z=z_center, ry=90.0))

    # 8 diagonal steel corner spikes protruding between the gear rings
    with s3d.facets(4):
        for idx, (sx, sy, sz) in enumerate((
            (1, 1, 1), (-1, 1, 1), (1, -1, 1), (-1, -1, 1),
            (1, 1, -1), (-1, 1, -1), (1, -1, -1), (-1, -1, -1),
        )):
            mag = math.sqrt(3.0)
            nx, ny, nz = sx / mag, sy / mag, sz / mag
            theta = math.degrees(math.acos(nz))
            phi = math.degrees(math.atan2(ny, nx))
            sp = s3d.material(s3d.cone(f"corner_spike_{idx}", 28.0, 58.0, d2=2.0), *STEEL)
            parts.append(s3d.at(sp, x=nx * 64.0, y=ny * 64.0, z=z_center + nz * 64.0, ry=theta, rz=phi))

        # Tall crown finial spike (+Z)
        crown = s3d.material(s3d.cone("crown_finial_spike", 34.0, 108.0, d2=2.0), *STEEL)
        parts.append(s3d.at(crown, z=z_center + 70.0))

    asm = s3d.assembly("melee_clockwork_morningstar", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
