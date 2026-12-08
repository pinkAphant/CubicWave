"""Octagonal red panettone carton, ribbon loop, and exposed domed fruitcake."""
import sand3d as s3d

RED = ("fabric", "#B82525")
BRASS = ("brass", "#D4A843")
CAKE = ("oak", "#C88A4B")


def build():
    parts = []
    with s3d.facets(8):
        carton = s3d.at(s3d.material(s3d.cylinder("octagonal_carton", 126, 150), *RED), x=-42, z=0)
        carton = s3d.shell(carton, 10, open="+Z")
        cake = s3d.at(s3d.material(s3d.cylinder("fruitcake_body", 84, 80), *CAKE), x=63, y=0, z=10)
        dome = s3d.at(s3d.material(s3d.dome("fruitcake_dome", 84, 40), *CAKE), x=63, z=90)
        cake_foot = s3d.at(s3d.material(s3d.cylinder("fruitcake_foot", 60, 10), *CAKE), x=63, z=0)
        loop_post = s3d.at(s3d.material(s3d.box("ribbon_loop_post", 12, 12, 50), *BRASS), x=-42, z=154)
        ribbon = s3d.at(s3d.material(s3d.box("vertical_ribbon", 16, 210, 150), *BRASS), x=-42, z=4)
        handle = s3d.at(s3d.material(s3d.torus("ribbon_carry_loop", 60, 12), *BRASS), x=-42, z=204, rx=90)
        parts.extend([carton, cake, dome, cake_foot, loop_post, ribbon, handle])
    return s3d.assembly("xmas_panettone_box_ribbon", *parts)
