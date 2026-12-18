"""Vintage 1970s Super-8 movie camera with pistol grip."""
import sand3d as s3d

BODY = ("painted_metal", "#23262C")
WALNUT = ("walnut", "#6E3820")
CHROME = ("chrome", "#D8DEE6")
GRIP = ("plastic", "#1E2024")
LENS_GLASS = ("glass", "#2A3A4C")


def build():
    parts = []
    # Pistol grip seated at z=0
    grip = s3d.at(s3d.material(s3d.box("pistol_grip", 34, 38, 76), *GRIP), x=-58, y=0, z=0)
    parts.append(grip)

    # Main camera body (132 x 64 x 118)
    body = s3d.at(s3d.material(s3d.box("camera_body", 132, 64, 118), *BODY), x=0, y=0, z=72)
    parts.append(body)

    # Walnut side trim panel
    trim = s3d.at(s3d.material(s3d.box("walnut_side_trim", 108, 68, 76), *WALNUT), x=0, y=0, z=92)
    parts.append(trim)

    # Protruding chrome zoom lens + glass element
    with s3d.facets(8):
        lens = s3d.at(s3d.material(s3d.cylinder("zoom_lens", 48, 56), *CHROME), x=18, y=-32, z=132, rx=90)
        glass = s3d.at(s3d.material(s3d.cylinder("lens_glass", 38, 10), *LENS_GLASS), x=18, y=-86, z=132, rx=90)
        parts.extend([lens, glass])

    # Top film magazine reel housing
    mag = s3d.at(s3d.material(s3d.box("film_magazine", 104, 52, 34), *BODY), x=-4, y=0, z=186)
    parts.append(mag)

    return s3d.assembly("hobby_film_camera_super8_vintage", *parts)
