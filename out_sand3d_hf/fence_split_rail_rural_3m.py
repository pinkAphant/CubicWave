"""Rustic rural pasture 3-rail split-timber fence module on C12 3000mm span at
z=0 (3000x180x1260mm). Two rough 6-facet bark mortised end posts joined by three
slightly irregular horizontal 6-facet oak split rails.
"""
import sand3d as s3d

BARK = ("bark", "#6B4A2E")
OAK = ("oak", "#8A6A42")


def build():
    parts = []
    with s3d.facets(6):
        for sx in (-1, 1):
            tag = "w" if sx < 0 else "e"
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"split_post_{tag}", 180, 1260),
                       x=sx * 1410, z=0), *BARK))
        rails = ((360, 108, 0), (720, 208, 0), (1080, 104, -8))
        for j, (zc, dd, dy) in enumerate(rails):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"split_rail_{j}", dd, 2992),
                       x=-1496, y=dy, z=zc, ry=90), *OAK))
    return s3d.assembly("fence_split_rail_rural_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_split_rail_rural_3m.glb")
