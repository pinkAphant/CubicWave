"""Four-high stacked jack-o'-lantern totem pole (420x420x1120 mm)."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
PUMPKIN = ("plastic", "#E6681C")
GLOW = ("light", "#FFA828")
STEM = ("bark", "#3E2B1A")


def build():
    parts = []
    with s3d.facets(10):
        # Square oak planter base (420x420x140)
        planter = s3d.at(s3d.material(s3d.box("oak_planter_base", 420, 420, 140), *OAK), z=0)
        parts.append(planter)

        # Central oak totem pole skewering 4 pumpkins
        pole = s3d.at(s3d.material(s3d.box("totem_oak_pole", 64, 64, 980), *OAK), z=140)
        parts.append(pole)

        # Four vertically skewered carved pumpkins
        for i in range(4):
            pz = 140 + i * 210
            dia = 220 - i * 10
            pump = s3d.at(s3d.material(s3d.sphere(f"pumpkin_{i}", dia), *PUMPKIN), z=pz)
            glow = s3d.at(s3d.material(s3d.box(f"pumpkin_glow_{i}", 48, 48, 48), *GLOW), y=-dia // 2 + 10, z=pz + dia // 2 - 24)
            stem = s3d.at(s3d.material(s3d.box(f"pumpkin_stem_{i}", 24, 24, 36), *STEM), z=pz + dia - 10)
            parts.extend([pump, glow, stem])

    return s3d.assembly("sd_jack_lantern_cluster_totem_pole_four", *parts)
