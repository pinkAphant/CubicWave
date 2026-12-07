"""fireplace_mantel_modern_concrete — 1800x480x1220 mm poured-concrete fireplace
with log storage niche, recessed steel-lined firebox, amber flame bar, and
floating walnut mantel beam, front at -Y, floor z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D9094")
WALNUT = ("walnut", "#5B3A21")
STEEL = ("steel", "#24272B")
FLAME = ("light", "#FF7A26")


def build():
    parts = []
    hearth = s3d.at(s3d.box("concrete_hearth_bench", 1800, 480, 240), z=0)
    hearth = s3d.cut(hearth, s3d.at(
        s3d.box("log_storage_niche", 480, 300, 180), x=630, y=-100, z=30))
    parts.append(s3d.material(hearth, *CONCRETE))

    surround = s3d.at(s3d.box("concrete_surround", 1800, 360, 880), z=240)
    surround = s3d.cut(surround, s3d.at(
        s3d.box("firebox_opening", 1080, 400, 420), y=-20, z=380))
    parts.append(s3d.material(surround, *CONCRETE))

    liner = s3d.at(s3d.box("steel_firebox_liner", 1080, 30, 420), y=150,
                   z=380)
    parts.append(s3d.material(liner, *STEEL))
    flame = s3d.at(s3d.box("amber_flame_bar", 760, 60, 70), y=60, z=380)
    parts.append(s3d.material(flame, *FLAME))

    mantel = s3d.at(s3d.box("walnut_mantel_beam", 1800, 340, 100), z=1120)
    parts.append(s3d.material(mantel, *WALNUT))
    return s3d.assembly("fireplace_mantel_modern_concrete", *parts)
