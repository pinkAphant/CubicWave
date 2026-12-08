"""Split Amethyst Geode Cluster 820x760x940 mm seated at z=0: rough gray rock outer boulder shell split open to reveal twenty faceted glowing purple quartz points."""
import sand3d as s3d

ROCK = ("rock", "#686C72")
AMETHYST = ("light", "#A848FF")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("geode_base", 820, 220), *ROCK), z=0)
        parts.append(base)
        # Split outer boulder shell: two half shells flanking the open cavity
        shell_l = s3d.at(s3d.material(s3d.sphere("shell_left", 760), *ROCK), x=-260, z=120)
        shell_r = s3d.at(s3d.material(s3d.sphere("shell_right", 760), *ROCK), x=260, z=120)
        parts.extend([shell_l, shell_r])
    with s3d.facets(6):
        # Twenty faceted glowing purple quartz points rising from the cavity
        for i in range(20):
            ang = i * 0.9
            r = 60 + (i % 5) * 45
            h = 300 + (i % 4) * 120
            x = int(r * 0.8 * (1 if i % 2 == 0 else -1))
            y = int(r * 0.6 * (1 if i % 3 == 0 else -1))
            sp = s3d.at(s3d.material(s3d.cone(f"amethyst_point_{i}", 90, h, d2=12), *AMETHYST),
                        x=x, y=y, z=180 + (i % 3) * 40, rz=ang * 30)
            parts.append(sp)
    return s3d.assembly("crystal_node_amethyst_geode", *parts)
