"""Three-legged pine cobra stand cradling an iridescent ceramic abalone shell and sage bundle."""
import sand3d as s3d

PINE = ("pine", "#A87E52")
ABALONE = ("ceramic", "#5898A8")
SAGE = ("leaf", "#7A9472")
EMBER = ("light", "#FF6B35")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-34, -22), (34, -22), (0, 32))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cobra_leg_{i}", 18, 24), *PINE), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("cobra_hood", 76), *PINE), y=12, z=20))
        parts.append(s3d.at(s3d.material(s3d.sphere("cobra_head", 34), *PINE), y=-24, z=52))
        parts.append(s3d.at(s3d.material(s3d.sphere("abalone_shell", 64), *ABALONE), y=18, z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sage_bundle", 14, 110), *SAGE), y=-10, z=24, rx=68))
        parts.append(s3d.at(s3d.material(s3d.sphere("sage_ember", 12), *EMBER), y=-62, z=64))
    return s3d.assembly("incense_abalone_smudge", *parts)
