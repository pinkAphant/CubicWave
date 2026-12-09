"""Stylized low-poly log-flume boat bumper car seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#6A4224")
LEATHER = ("leather", "#8C3B2B")
STEEL = ("brushed_steel", "#B8C2CC")
RUBBER = ("rubber", "#22252A")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(12):
        # Four chunky rubber bumper wheels at z=0
        for wx in (-420, 420):
            for wy in (-820, 820):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"bumper_wheel_{wx}_{wy}", 220, 110), *RUBBER),
                    x=wx,
                    y=wy,
                    z=110,
                    ry=90,
                )
                parts.append(wheel)

        # Carved hollowed-log flume boat hull (1050 x 2650 x 980)
        hull_outer = s3d.at(
            s3d.material(s3d.cylinder("flume_boat_hull", 980, 2650), *WALNUT),
            y=1325,
            z=490,
            rx=90,
        )
        hull_cut = s3d.at(
            s3d.cylinder("flume_boat_cavity", 760, 2100),
            y=1050,
            z=320,
            rx=90,
        )
        hull = s3d.cut(hull_outer, hull_cut)
        parts.append(hull)

        # Brass bow splash rail & grab handles
        bow_rail = s3d.at(
            s3d.material(s3d.torus("bow_splash_rail", 820, 44), *BRASS),
            y=-1280,
            z=490,
            rx=90,
        )
        parts.append(bow_rail)

        for hy in (-320, 320):
            for hx in (-440, 440):
                handle = s3d.at(
                    s3d.material(s3d.cylinder(f"grab_handle_{hx}_{hy}", 36, 180), *STEEL),
                    x=hx,
                    y=hy,
                    z=490,
                )
                parts.append(handle)

        # Tandem padded leather seats inside the log hull
        for sy in (-420, 380):
            seat = s3d.at(
                s3d.material(s3d.box(f"flume_seat_{sy}", 620, 420, 140), *LEATHER),
                y=sy,
                z=220,
            )
            back = s3d.at(
                s3d.material(s3d.box(f"flume_seat_back_{sy}", 620, 110, 380), *LEATHER),
                y=sy + 180,
                z=280,
            )
            parts.extend([seat, back])

    return s3d.assembly("ev_bumper_car_log_flume_boat", *parts)
