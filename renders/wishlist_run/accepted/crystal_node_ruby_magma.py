"""Ruby Magma-Crust Node 880x840x960 mm seated at z=0: cracked obsidian `rock` (#282428) volcanic crust with glowing `light` (#ff3828) ruby crystal spikes erupting from fissures (`s3d.facets(6)`)."""
import sand3d as s3d

ROCK = ("rock", "#282428")
RUBY = ("light", "#ff3828")


def build():
    parts = []
    with s3d.facets(7):
        crust = s3d.cone("obsidian_crust", 880, 320, 560)
        parts.append(s3d.material(s3d.at(crust, z=0), *ROCK))
        for i, (x, y, h, d) in enumerate(((-180, -60, 640, 200), (140, 80, 520, 170), (20, -160, 420, 150), (-80, 160, 380, 140))):
            parts.append(s3d.material(s3d.at(s3d.cone(f"ruby_spike_{i}", d, h, d * 0.2), x=x, y=y, z=280), *RUBY))
    return s3d.assembly("crystal_node_ruby_magma", *parts)
