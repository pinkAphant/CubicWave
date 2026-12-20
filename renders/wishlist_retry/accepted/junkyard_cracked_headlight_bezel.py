"""Salvaged twin-lamp headlight bezel bucket with one intact glass lamp and one empty socket."""
import sand3d as s3d

CHROME = ("chrome", "#B8C0C6")
GLASS = ("glass", "#D8EEF4")
DARK = ("painted_metal", "#22252A")

W, D, H = 480, 220, 280


def build():
    parts = []
    # Chrome housing holding twin lamp buckets (480 x 220 x 280)
    housing = s3d.at(
        s3d.material(s3d.box("headlight_chrome_housing", 480, 180, 280), *CHROME),
        y=20,
        z=0,
    )
    parts.append(housing)

    # Left intact glass lamp + right empty socket (recessed dark cylinder)
    with s3d.facets(12):
        lamp_glass = s3d.at(
            s3d.material(s3d.cylinder("intact_glass_lamp", 160, 44), *GLASS),
            x=-110,
            y=-64,
            z=140,
            rx=90,
        )
        socket_void = s3d.at(
            s3d.material(s3d.cylinder("empty_socket_void", 160, 44), *DARK),
            x=110,
            y=-64,
            z=140,
            rx=90,
        )
        parts.extend([lamp_glass, socket_void])

    return s3d.assembly("junkyard_cracked_headlight_bezel", *parts)
