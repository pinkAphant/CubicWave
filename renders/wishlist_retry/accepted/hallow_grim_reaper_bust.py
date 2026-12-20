import sand3d as s3d

VELVET = ("velvet", "#181A1E")
VOID = ("velvet", "#040507")
BONE = ("ceramic", "#E5E0D5")
LIGHT = ("light", "#38BDF8")
IRON = ("brushed_steel", "#343A42")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reaper_plinth", 210, 24), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("draped_reaper_cloak", 220, 220, d2=110), *VELVET), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("hooded_reaper_head", 120), *VELVET), z=210))
        parts.append(s3d.at(s3d.material(s3d.sphere("shadowy_void_face", 76), *VOID), y=-42, z=235))
        parts.append(s3d.at(s3d.material(s3d.sphere("bony_reaper_hand", 48), *BONE), x=-78, y=-20, z=150))
        parts.append(s3d.at(s3d.material(s3d.box("spectral_lantern_glow", 62, 62, 82), *LIGHT), x=-78, y=-20, z=64))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_top_cap", 72, 72, 14), *IRON), x=-78, y=-20, z=146))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_base", 72, 72, 14), *IRON), x=-78, y=-20, z=50))
        for i, (x, y) in enumerate(((-110, -52), (-46, -52), (-110, 12), (-46, 12))):
            parts.append(s3d.at(s3d.material(s3d.box(f"lantern_cage_bar_{i}", 10, 10, 82), *IRON), x=x, y=y, z=64))
        parts.append(s3d.at(s3d.material(s3d.torus("lantern_handle", 58, 10), *IRON), x=-78, y=-20, z=160, rx=90))
    return s3d.assembly("hallow_grim_reaper_bust", *parts)
