"""kit_glass_tall_highball: 78 x 78 x 168 mm Tall 12-gon highball with amber drink and striped straw."""
import sand3d as s3d

GLASS = ("glass", "#D8EFF2")
AMBER = ("water", "#D88934")
STRAW = ("glossy_plastic", "#E64A3E")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("highball_glass", 78, 168), *GLASS), z=0)
        cavity = s3d.at(s3d.cylinder("highball_cavity", 58, 148), z=20)
        body = s3d.cut(body, cavity)
        drink = s3d.at(s3d.material(s3d.cylinder("amber_drink", 56, 118), *AMBER), z=20)
        straw = s3d.at(s3d.material(s3d.cylinder("drinking_straw", 10, 108), *STRAW),
                        x=10, y=0, z=60, rx=-12)
    return s3d.assembly("kit_glass_tall_highball", body, drink, straw)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_glass_tall_highball.glb")
