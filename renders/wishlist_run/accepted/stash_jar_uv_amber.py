"""UV-blocking amber apothecary jar with ribbed black screw lid."""
import sand3d as s3d

AMBER = ("glass", "#9c5220")
BLACK = ("plastic", "#202327")


def build():
    with s3d.facets(12):
        # Hollow amber glass jar (d=88, h=112)
        jar_outer = s3d.cylinder("amber_jar_outer", 88, 112)
        jar_cav = s3d.at(s3d.cylinder("amber_jar_cavity", 72, 100), x=0, y=0, z=12)
        jar = s3d.at(s3d.material(s3d.cut(jar_outer, jar_cav), *AMBER), x=0, y=0, z=0)

        # Ribbed black screw lid (d=88, h=22)
        lid = s3d.at(s3d.material(s3d.cylinder("screw_lid", 88, 22), *BLACK), x=0, y=0, z=112)

    ribs = []
    for i in range(8):
        rib = s3d.at(
            s3d.material(s3d.box(f"lid_rib_{i}", 6, 6, 18), *BLACK),
            x=0,
            y=42,
            z=114,
            rz=i * 45,
        )
        ribs.append(rib)

    return s3d.assembly("stash_jar_uv_amber", jar, lid, *ribs)
