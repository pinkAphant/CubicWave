"""Vintage 1970s Super-8 movie camera with pistol grip (210x85x220 mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#23262C")
WALNUT = ("walnut", "#6E3820")
CHROME = ("chrome", "#D8DEE6")
GRIP = ("plastic", "#1E2024")


def build():
    parts = []
    # Pistol grip seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("grip_foot", 42, 48, 14), *GRIP), x=-55, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("grip_stem", 34, 38, 76), *GRIP), x=-55, z=14))
    # Main camera body
    parts.append(s3d.at(s3d.material(s3d.box("camera_body", 150, 62, 110), *BODY), x=-15, z=90))
    # Walnut side trim panels
    parts.append(s3d.at(s3d.material(s3d.box("walnut_trim_l", 12, 66, 90), *WALNUT), x=-84, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_trim_r", 12, 66, 90), *WALNUT), x=54, z=100))
    # Protruding chrome zoom lens
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("zoom_lens", 48, 60), *CHROME), x=15, y=-31, z=145, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_hood", 56, 20), *GRIP), x=15, y=-81, z=145, rx=90))
    # Top viewfinder hump reaching z=220
    parts.append(s3d.at(s3d.material(s3d.box("viewfinder", 48, 44, 20), *BODY), x=-15, z=200))
    return s3d.assembly("hobby_film_camera_super8_vintage", *parts)
