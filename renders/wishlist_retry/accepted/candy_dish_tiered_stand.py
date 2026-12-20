"""Two-tier cut-glass bonbon stand with brass center rod and ring handle."""
import sand3d as s3d

GLASS = ("glass", "#E6F4F8")
BRASS = ("brass", "#D6B04A")


def build():
    with s3d.facets(8):
        # Lower 196 mm scalloped plate at z=0
        lower_base = s3d.at(s3d.cylinder("lower_plate_base", 196, 12), z=0)
        lower_rim = s3d.at(s3d.tube("lower_plate_rim", 196, 172, 22), z=12)
        lower_plate = s3d.join(lower_base, lower_rim)

        # Center brass rod connecting lower and upper tiers
        rod = s3d.at(s3d.cylinder("center_brass_rod", 16, 190), z=12)

        # Upper 136 mm dish at z=202
        upper_base = s3d.at(s3d.cylinder("upper_plate_base", 136, 12), z=202)
        upper_rim = s3d.at(s3d.tube("upper_plate_rim", 136, 112, 22), z=214)
        upper_plate = s3d.join(upper_base, upper_rim)

        # Brass ring handle on top of rod (z=214..236)
        ring_handle = s3d.at(s3d.torus("brass_ring_handle", 44, 10), z=214)

    return s3d.assembly(
        "candy_dish_tiered_stand",
        s3d.material(lower_plate, *GLASS),
        s3d.material(rod, *BRASS),
        s3d.material(upper_plate, *GLASS),
        s3d.material(ring_handle, *BRASS),
    )
