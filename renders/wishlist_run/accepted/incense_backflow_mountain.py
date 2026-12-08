"""Ceramic rock backflow waterfall incense burner with stepped cascade ledges."""
import sand3d as s3d

ROCK = ("rock", "#5a5c60")
MIST = ("smoke", "#dce4ec")
EMBER = ("light", "#ff7a2a")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped ceramic cascade base seated at z=0
        base = s3d.chamfer(s3d.box("rock_cascade_base", 128, 128, 24), 6)
        step_1 = s3d.at(s3d.chamfer(s3d.box("rock_cascade_step_1", 96, 96, 24), 6), z=24)
        step_2 = s3d.at(s3d.chamfer(s3d.box("rock_cascade_step_2", 64, 64, 24), 6), z=48)
        parts.extend([s3d.material(base, *ROCK), s3d.material(step_1, *ROCK), s3d.material(step_2, *ROCK)])

        # Top cone perch holding incense cone + glowing ember tip
        perch = s3d.at(s3d.cone("incense_cone_perch", 44, 56, d2=10), z=72)
        ember = s3d.at(s3d.sphere("incense_ember_tip", 12), z=128)
        parts.extend([s3d.material(perch, *ROCK), s3d.material(ember, *EMBER)])

        # Pooling mist cloud around the base
        for i, (mx, my, md, mz) in enumerate(((-36, -24, 48, 12), (34, 26, 44, 16), (0, -38, 40, 10), (0, 36, 42, 14))):
            mist = s3d.at(s3d.sphere(f"pooling_mist_{i}", md), x=mx, y=my, z=mz)
            parts.append(s3d.material(mist, *MIST))

    return s3d.assembly("incense_backflow_mountain", *parts)
