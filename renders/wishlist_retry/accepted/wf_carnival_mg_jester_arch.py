"""Grand Bourbon Street Mardi Gras jester crown arch."""
import sand3d as s3d

PURPLE = ("painted_metal", "#6E2585")
GOLD = ("brass", "#E0B43E")
GREEN = ("painted_metal", "#2A7B42")
RED = ("painted_metal", "#B82424")

WIDTH = 2600
DEPTH = 540
HEIGHT = 2750


def build():
    parts = []
    # Base plinths at z=0 (2400 mm wide)
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"plinth_{side}", 240, DEPTH, 120), *PURPLE), x=sx * 1080, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pillar_{side}", 160, 180, 2280), *PURPLE), x=sx * 1080, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"capital_{side}", 240, 240, 100), *GOLD), x=sx * 1080, z=2400))

    # Curved top arch lintel (2600 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("arch_lintel", WIDTH, 200, 180), *PURPLE), z=2480))

    # Oversized golden jester mask crest centered at z=2520..2750
    parts.append(s3d.at(s3d.material(s3d.box("jester_mask_crest", 420, 120, 230), *GOLD), z=2520))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("spire_left", 160), *RED), x=-320, z=2590))
        parts.append(s3d.at(s3d.material(s3d.sphere("spire_right", 160), *GREEN), x=320, z=2590))
        parts.append(s3d.at(s3d.material(s3d.sphere("center_plume", 180), *GOLD), z=2570))

    return s3d.assembly("wf_carnival_mg_jester_arch", *parts)
