"""Vintage cylindrical brass WWI-style trench petrol lighter seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B8903C")
STEEL = ("brushed_steel", "#A6ACB2")
DARK_STEEL = ("steel", "#34383E")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("trench_base_ring", 24, 10), *BRASS),
            z=0,
        )
        fuel_reservoir = s3d.at(
            s3d.material(s3d.cylinder("trench_fuel_reservoir", 22, 42), *BRASS),
            z=10,
        )
        chimney_collar = s3d.at(
            s3d.material(s3d.cylinder("trench_chimney_collar", 24, 8), *BRASS),
            z=52,
        )
        chimney = s3d.at(
            s3d.material(s3d.cylinder("trench_chimney_tube", 14, 10), *DARK_STEEL),
            z=60,
        )

    # Sliding sleeve wind-guard ribs (offset slightly in X to avoid coplanar z-fighting)
    guard_ribs = []
    for i in range(4):
        rib = s3d.at(
            s3d.material(s3d.box(f"wind_guard_rib_{i}", 24, 4, 4), *STEEL),
            x=0,
            y=-10 + i * 6,
            z=54,
        )
        guard_ribs.append(rib)

    thumb_wheel = s3d.at(
        s3d.material(s3d.box("trench_thumb_wheel", 8, 10, 10), *DARK_STEEL),
        x=10,
        y=0,
        z=44,
    )

    return s3d.assembly(
        "lighter_trench_petrol",
        base_ring,
        fuel_reservoir,
        chimney_collar,
        chimney,
        thumb_wheel,
        *guard_ribs,
    )
