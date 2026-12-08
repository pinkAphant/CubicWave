"""participation_rosette_stand — 98x52x165 mm pleated blue rosette on an oak easel.

12-facet rosette medallion (d=98, 12 mm thick, facets(12)) with a gold centre
disc, twin dangling swallowtail ribbons, and a small oak easel seated flush at
z=0.
"""
import sand3d as s3d

BLUE = ("fabric", "#3878C8")
GOLD = ("brass", "#E0B43E")
OAK = ("oak", "#9A6E40")

ROSETTE_Z = 60


def build():
    parts = []
    with s3d.facets(12):
        rosette = s3d.at(s3d.material(s3d.cylinder("rosette_medallion", 98, 12), *BLUE),
                         y=6, z=ROSETTE_Z, rx=90)
        parts.append(rosette)
    with s3d.facets(8):
        centre = s3d.at(s3d.material(s3d.cylinder("rosette_centre_disc", 44, 16), *GOLD),
                        y=8, z=ROSETTE_Z - 22, rx=90)
        parts.append(centre)

    # twin dangling swallowtail ribbons
    for sx in (-1, 1):
        ribbon = s3d.at(s3d.material(s3d.box(f"swallowtail_ribbon_{sx}", 20, 8, 56), *BLUE),
                        x=sx * 16, y=0, z=0)
        parts.append(ribbon)

    # small oak easel: two splayed legs + crossbar
    for sx in (-1, 1):
        leg = s3d.at(s3d.material(s3d.box(f"easel_leg_{sx}", 10, 10, 120), *OAK),
                     x=sx * 30, y=16, z=0)
        parts.append(leg)
    crossbar = s3d.at(s3d.material(s3d.box("easel_crossbar", 70, 10, 10), *OAK),
                      y=16, z=40)
    parts.append(crossbar)

    return s3d.assembly("participation_rosette_stand", *parts)
