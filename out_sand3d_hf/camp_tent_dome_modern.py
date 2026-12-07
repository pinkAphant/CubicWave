"""camp_tent_dome_modern — 2400x2400x1480 mm faceted hexagonal dome camping tent.

Raised dark plastic tub floor (d=2360, z=0..90), faceted hollow 6-sided orange fabric
dome shell (wall 20mm) crossed by two arched fiberglass pole hoops, a hooded grey
rainfly cap, and a genuine open arched entry vestibule on +Y revealing the hollow
sleeping floor. Static. Materials: plastic, fabric, aluminium.
"""
import sand3d as s3d

TUB = ("plastic", "#33383c")
ORANGE = ("fabric", "#e86818")
GREY = ("fabric", "#8a9096")
POLE = ("plastic", "#c8ccd0")
ALU = ("aluminium", "#b9bec2")

TUB_H = 90
DOME_H = 1300


def build():
    parts = []
    with s3d.facets(6):
        tub = s3d.cylinder("tub_floor", 2360, TUB_H)
        parts.append(s3d.material(s3d.at(tub, z=0), *TUB))

        # hollow faceted dome shell, wall 20mm, with open arched entry on +Y
        dome = s3d.at(s3d.dome("dome_shell", 2300, DOME_H), z=TUB_H)
        inner = s3d.at(s3d.dome("dome_cavity", 2260, DOME_H - 20), z=TUB_H + 4)
        dome = s3d.cut(dome, inner)
        entry = s3d.at(s3d.box("entry_cut", 720, 900, 760), y=1000, z=TUB_H + 4)
        arch = s3d.at(s3d.cylinder("entry_arch_cut", 720, 900), y=1450, z=TUB_H + 764, rx=90)
        dome = s3d.cut(dome, entry, arch)
        parts.append(s3d.material(dome, *ORANGE))

        # hooded grey rainfly cap
        fly = s3d.dome("rainfly_cap", 1500, 520)
        parts.append(s3d.material(s3d.at(fly, y=120, z=960), *GREY))

    # two arched fiberglass pole hoops (vertical tori clipped into the tub rim so
    # no cut face lands coplanar with the tub top)
    with s3d.facets(8):
        for i, rot in enumerate(({"rx": 90}, {"ry": 90})):
            hoop = s3d.torus(f"pole_hoop_{i}", 2366, 34)
            hoop = s3d.at(hoop, z=97 + 5 * i, **rot)
            clip = s3d.at(s3d.box(f"hoop_clip_{i}", 4000, 4000, 2000), z=86 - 2000)
            hoop = s3d.cut(hoop, clip)
            parts.append(s3d.material(hoop, *POLE))

    # hub cap where the hoops cross at the crown
    with s3d.facets(8):
        hub = s3d.cylinder("hoop_hub", 90, 50)
        parts.append(s3d.material(s3d.at(hub, z=1255), *ALU))
    return s3d.assembly("camp_tent_dome_modern", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/camp_tent_dome_modern.glb")
