"""800x1100x2100 mm stylized low-poly high striker (kids mini striker) seated at z=0: colorful painted_metal (#3898d8) toddler strength tower with oversized rubber (#e8b820) foam mallet and clown-face bell cap."""
import sand3d as s3d

BLUE = ("painted_metal", "#3898D8")
YELLOW = ("rubber", "#E8B820")
RED = ("painted_metal", "#E03838")
WHITE = ("painted_metal", "#F4F4F0")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_disc", 800, 60), *BLUE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_column", 140, 1840), *BLUE), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_cap", 260, 200), *YELLOW), z=1900))
        parts.append(s3d.at(s3d.material(s3d.sphere("clown_nose", 90), *RED), y=-130, z=1980))
        parts.append(s3d.at(s3d.material(s3d.sphere("clown_eye_l", 40), *BLACK), x=-50, y=-120, z=2020))
        parts.append(s3d.at(s3d.material(s3d.sphere("clown_eye_r", 40), *BLACK), x=50, y=-120, z=2020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_handle", 48, 620), *YELLOW), x=320, y=-120, z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("foam_mallet_head", 220, 260), *WHITE), x=320, y=-120, z=680))
    return s3d.assembly("ev_high_striker_kids_mini_striker", *parts)
