"""Pierced soapstone lattice dome over a terracotta diya core casting warm light."""
import sand3d as s3d

MARBLE = ("marble", "#9E988C")
TERRA = ("ceramic", "#B85C38")
FLAME = ("light", "#FFAA33")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("marble_base", 160, 16), *MARBLE), z=0)
        core = s3d.at(s3d.material(s3d.cone("terracotta_diya", 110, 48, d2=140), *TERRA), z=16)
        flame = s3d.at(s3d.material(s3d.cone("diya_flame", 24, 32, d2=4), *FLAME), z=64)

    with s3d.facets(8):
        dome = s3d.at(s3d.material(s3d.cylinder("marble_dome", 150, 58), *MARBLE), z=16)
        dome = s3d.cut(dome, s3d.at(s3d.cylinder("dome_cavity", 120, 58), z=16))
        # 4 pierced lattice windows cut through the dome wall
        for i in range(4):
            dome = s3d.cut(dome, s3d.at(s3d.box(f"lattice_cut_{i}", 40, 40, 34), z=28, rz=i * 90))

    return s3d.assembly("wf_diwali_soapstone_carved_diya", base, core, flame, dome)
