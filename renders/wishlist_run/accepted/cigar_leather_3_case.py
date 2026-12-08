"""Three-finger leather cigar travel case with stitched seams and bark caps."""
import sand3d as s3d

LEATHER = ("leather", "#5c3824")
BARK = ("bark", "#6c4428")
THREAD = ("fabric", "#d4b483")


def build():
    parts = []
    with s3d.facets(8):
        for i, cx in enumerate((-26, 0, 26)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leather_cigar_{i}", 24, 148), *LEATHER), x=cx, y=0, z=10))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bark_cap_{i}", 22, 10), *BARK), x=cx, y=0, z=158))
    parts.append(s3d.at(s3d.material(s3d.box("case_cradle", 82, 34, 12), *LEATHER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stitch_seam", 76, 10, 10), *THREAD), z=12))
    return s3d.assembly("cigar_leather_3_case", *parts)
