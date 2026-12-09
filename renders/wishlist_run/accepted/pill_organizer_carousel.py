"""Round rotating 7-slice pie-wedge pill carousel with clear top dial."""
import sand3d as s3d

WHITE = ("plastic", "#F0F2F5")
CLEAR = ("glass", "#EAF4F8")
BLUE = ("plastic", "#3B82C4")


def build():
    with s3d.facets(21):
        base = s3d.at(s3d.material(s3d.cylinder("carousel_base", 112, 18), *WHITE), z=0)
        dial = s3d.at(s3d.material(s3d.cylinder("clear_top_dial", 108, 10), *CLEAR), z=18)
        button = s3d.at(s3d.material(s3d.cylinder("center_push_button", 24, 10), *BLUE), z=18)
    return s3d.assembly("pill_organizer_carousel", base, dial, button)
