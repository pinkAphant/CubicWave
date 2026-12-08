import sand3d as s3d

WIDTH = 920
LENGTH = 2400
THICKNESS = 12
VELVET = ("velvet", "#b82525")
BRASS = ("brass", "#d4a843")


def build():
    runner = s3d.at(s3d.material(s3d.chamfer(s3d.box("plush_crimson_runner", 880, 2320, 12), 2), *VELVET), z=0)
    rails = []
    for x in (-450, 450):
        rails.append(s3d.at(s3d.material(s3d.box("brass_long_border", 20, 2400, 10), *BRASS), x=x, z=0))
    rails.append(s3d.at(s3d.material(s3d.box("brass_end_border", 880, 20, 10), *BRASS), y=-1190, z=0))
    with s3d.facets(8):
        curl = s3d.material(s3d.wire("curled_unrolled_carpet_end", [(-440, 1189, 11), (440, 1189, 11)], 22), *VELVET)
    return s3d.assembly("party_red_carpet_runner_roll", runner, curl, *rails)
