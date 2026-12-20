"""Classic silver gravy boat on scalloped saucer with C-scroll handle and ladle."""
import sand3d as s3d

CHROME = ("chrome", "#CFD8E0")
LADLE = ("chrome", "#DCE2E8")


def build():
    with s3d.facets(10):
        # Scalloped oval underplate seated at z=0
        saucer = s3d.at(
            s3d.material(s3d.cylinder("scalloped_saucer", 130, 10), *CHROME),
            x=-20,
            z=0,
        )

        # Spouted boat vessel (hollowed)
        boat_outer = s3d.at(
            s3d.material(s3d.cylinder("gravy_boat_vessel", 100, 72), *CHROME),
            x=-20,
            z=10,
        )
        boat_cut = s3d.at(
            s3d.cylinder("boat_cavity", 84, 64),
            x=-20,
            z=22,
        )
        boat = s3d.cut(boat_outer, boat_cut)

        # Pointed pouring spout
        spout = s3d.at(
            s3d.material(s3d.wedge("boat_spout", 36, 24, 24), *CHROME),
            x=38,
            z=56,
            ry=-24,
        )

        # C-scroll handle on -X side
        handle = s3d.at(
            s3d.material(s3d.torus("c_scroll_handle", 48, 10), *CHROME),
            x=-76,
            z=46,
            ry=90,
        )

        # Resting pouring ladle on +Y side of saucer
        ladle_cup = s3d.at(
            s3d.material(s3d.cylinder("ladle_cup", 44, 22), *LADLE),
            x=-20,
            y=64,
            z=10,
        )
        ladle_handle = s3d.at(
            s3d.material(s3d.box("ladle_handle", 12, 66, 8), *LADLE),
            x=-20,
            y=100,
            z=24,
            rx=24,
        )

    return s3d.assembly(
        "sd_gravy_boat_silver_saucer_ladle",
        saucer,
        boat,
        spout,
        handle,
        ladle_cup,
        ladle_handle,
    )
