"""Crimson Dragon Med Helm with brass side-fin ears and central ridge crest."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#A81C24")
BRASS = ("brass", "#E2B44C")
DARK = ("steel", "#1D2025")


def build():
    parts = []
    with s3d.facets(10):
        # Hollowed lower helmet shell seated at z=0
        shell_raw = s3d.extrude("dragon_helm_shell", s3d.polygon(10, 250), 220)
        shell_cut = s3d.at(s3d.cylinder("dragon_helm_cut", 210, 190), z=-10)
        shell = s3d.at(s3d.material(s3d.cut(shell_raw, shell_cut), *CRIMSON), z=0)
        parts.append(shell)

        # Sweeping brass side-fin ears (spanning 290 mm X)
        for side, sx in [("left", -1), ("right", 1)]:
            fin = s3d.at(
                s3d.material(s3d.wedge(f"dragon_fin_{side}", 45, 120, 160, top=12), *BRASS),
                x=sx * 122,
                y=20,
                z=140,
                ry=sx * -22,
            )
            parts.append(fin)

    # Central brass ridge crest reaching z=400
    crest_base = s3d.at(s3d.material(s3d.box("dragon_crest_base", 24, 220, 24), *BRASS), y=10, z=216)
    crest_fin = s3d.at(s3d.material(s3d.wedge("dragon_crest_fin", 20, 240, 164, top=16), *BRASS), y=20, z=236)
    parts.extend([crest_base, crest_fin])

    # T-shaped dark visor slit
    visor_h = s3d.at(s3d.material(s3d.box("dragon_visor_h", 180, 16, 24), *DARK), y=-118, z=110)
    visor_v = s3d.at(s3d.material(s3d.box("dragon_visor_v", 24, 16, 90), *DARK), y=-122, z=60)
    parts.extend([visor_h, visor_v])

    return s3d.assembly("rpg_helm_dragon_med", *parts)
