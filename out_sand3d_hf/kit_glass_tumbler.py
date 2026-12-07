"""kit_glass_tumbler: 84 x 84 x 136 mm Heavy-bottomed 12-gon drinking tumbler."""
import sand3d as s3d

GLASS = ("glass", "#CFE8EE")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cone("tumbler_body", 72, 136, d2=84), *GLASS), z=0)
        cavity = s3d.at(s3d.cone("tumbler_cavity", 52, 116, d2=64), z=22)
        body = s3d.cut(body, cavity)
    return s3d.assembly("kit_glass_tumbler", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_glass_tumbler.glb")
