"""kit_fork_table: 36 x 210 x 14 mm Chunky brushed-steel dinner fork lying flat."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")


def build():
    handle = s3d.at(s3d.material(s3d.box("fork_handle", 18, 124, 12), *STEEL), y=-39, z=0)
    neck = s3d.at(s3d.material(s3d.box("fork_neck", 36, 26, 14), *STEEL), y=36, z=0)
    prongs = []
    for i, x in enumerate((-13, 0, 13)):
        prongs.append(s3d.at(s3d.box(f"fork_prong_{i}", 10, 64, 10), x=x, y=81, z=2))
    prong = s3d.join(prongs[0], *prongs[1:])
    s3d.material(prong, "brushed_steel", color="#CFD4DA")
    return s3d.assembly("kit_fork_table", handle, neck, prong)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_fork_table.glb")
