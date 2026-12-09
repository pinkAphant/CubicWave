"""Wooden test-tube rack with six bubbling neon elixirs."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
GLASS = ("glass", "#E6F4F8")
ELIXIRS = [
    ("lime", ("light", "#4ADE80")),
    ("magenta", ("light", "#D946EF")),
    ("cyan", ("light", "#38BDF8")),
    ("lime", ("light", "#4ADE80")),
    ("magenta", ("light", "#D946EF")),
    ("cyan", ("light", "#38BDF8")),
]


def build():
    parts = []
    with s3d.facets(8):
        for x in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.box(f"rack_end_{x}", 20, 110, 100), *OAK), x=x, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("rack_top", 320, 110, 20), *OAK), z=80))
        for i, (name, mat) in enumerate(ELIXIRS):
            x = -100 + i * 40
            tube = s3d.shell(s3d.cylinder(f"test_tube_{name}_{i}", 28, 110), 4)
            parts.append(s3d.at(s3d.material(tube, *GLASS), x=x, z=100))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"elixir_{name}_{i}", 20, 60), *mat), x=x, z=104))
    return s3d.assembly("hallow_mad_lab_beaker_rack", *parts)
