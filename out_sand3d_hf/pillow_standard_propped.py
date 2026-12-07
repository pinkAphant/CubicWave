"""pillow_standard_propped — 660x260x450 mm pillow propped at 68 deg, back lean at +Y."""
import sand3d as s3d

FABRIC = ("fabric", "#DCE3EA")


def _section(h, x):
    # profile (vertical_h, depth_150); after ry=90 width maps vertical
    prof = s3d.rect(h, 150, r=70)
    return s3d.at(prof, x=x, ry=90)


def build():
    with s3d.facets(10):
        body = s3d.loft(
            "pillow_body",
            _section(414, -330),  # pinched seam end
            _section(474, -250),
            _section(474, 250),
            _section(414, 330),   # pinched seam end
        )
    body = s3d.material(body, *FABRIC)
    # soft mid-face indentation on the -Y face
    dent = s3d.at(s3d.sphere("face_dent", 170), y=-100, z=200)
    body = s3d.cut(body, dent)
    # prop back (~68 deg from horizontal): top leans toward +Y, flat-trim base at z=0
    body = s3d.at(body, rx=-19.72, z=0, anchor="-Z")
    trim = s3d.at(s3d.box("base_trim_tool", 3000, 3000, 2000), z=-2000)
    body = s3d.cut(body, trim)
    body = s3d.at(body, z=0)
    return s3d.assembly("pillow_standard_propped", body)
