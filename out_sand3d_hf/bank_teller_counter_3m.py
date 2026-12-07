"""C12 3 m armored bank teller counter bay with glass bandit screen and cash drawers."""
import sand3d as s3d

WALNUT = ("walnut", "#52331E")
BRASS = ("brass", "#D4A446")
MARBLE = ("marble", "#E8E2D6")
GLASS = ("glass", "#DDF0F4")
STEEL = ("brushed_steel", "#AEB6BE")

WIDTH = 3000
DEPTH = 960
HEIGHT = 2150


def build():
    parts = []
    # Brass recessed toe-kick (z=0..100)
    toekick = s3d.at(s3d.material(s3d.box("teller_brass_toekick", WIDTH, DEPTH - 80, 100), *BRASS), y=20, z=0)
    # Stately walnut panelled front counter (z=100..1040), hollowed in back for clerk workspace & 2 cash drawers
    counter_outer = s3d.at(s3d.material(s3d.box("teller_walnut_counter", WIDTH, DEPTH - 40, 940), *WALNUT), z=100)
    clerk_cav = s3d.at(s3d.box("teller_clerk_cavity", 2800, 520, 860), y=240, z=100)
    drawer_cut_l = s3d.at(s3d.box("teller_drawer_cut_l", 560, 440, 180), x=-750, y=160, z=780)
    drawer_cut_r = s3d.at(s3d.box("teller_drawer_cut_r", 560, 440, 180), x=750, y=160, z=780)
    counter = s3d.cut(counter_outer, clerk_cav, drawer_cut_l, drawer_cut_r)
    parts.extend([toekick, counter])

    # Thick cream marble customer writing ledge at z=1040..1100 (depth 960 mm)
    ledge = s3d.at(s3d.material(s3d.box("teller_marble_ledge", WIDTH, DEPTH, 60), *MARBLE), z=1040)
    parts.append(ledge)

    # 3 solid brass mullions (stop cleanly underneath top rail) + 2 glass bays to z=2150
    for mx in (-1470, 0, 1470):
        mullion = s3d.at(s3d.material(s3d.box(f"teller_brass_mullion_{mx}", 60, 60, 990), *BRASS), x=mx, y=-180, z=1100)
        parts.append(mullion)
    top_rail = s3d.at(s3d.material(s3d.box("teller_brass_top_rail", WIDTH, 60, 60), *BRASS), y=-180, z=2090)
    glass_l = s3d.at(s3d.material(s3d.box("teller_bandit_glass_l", 1410, 20, 990), *GLASS), x=-735, y=-180, z=1100)
    glass_r = s3d.at(s3d.material(s3d.box("teller_bandit_glass_r", 1410, 20, 990), *GLASS), x=735, y=-180, z=1100)
    parts.extend([top_rail, glass_l, glass_r])

    # Twin brushed_steel cash deal trays & circular brass voice grilles
    for side, bx in [("left", -750), ("right", 750)]:
        deal_tray = s3d.at(s3d.material(s3d.box(f"teller_deal_tray_{side}", 320, 240, 16), *STEEL), x=bx, y=-180, z=1096)
        parts.append(deal_tray)
        with s3d.facets(10):
            voice_grille = s3d.at(
                s3d.material(s3d.cylinder(f"teller_voice_grille_{side}", 140, 28), *BRASS),
                x=bx,
                y=-180,
                z=1560,
                rx=90,
            )
            parts.append(voice_grille)

    # Two sliding steel cash drawers on prismatic joints teller_drawer_l / teller_drawer_r
    for dname, dx in [("teller_drawer_l", -750), ("teller_drawer_r", 750)]:
        dr_box = s3d.at(s3d.material(s3d.box(f"{dname}_box", 540, 420, 160), *STEEL), x=dx, y=220, z=790)
        dr_face = s3d.at(s3d.material(s3d.box(f"{dname}_face", 556, 20, 176), *WALNUT), x=dx, y=430, z=782)
        dr_pull = s3d.at(s3d.material(s3d.box(f"{dname}_pull", 140, 16, 20), *BRASS), x=dx, y=444, z=860)
        grp = s3d.group(f"{dname}_grp", dr_box, dr_face, dr_pull)
        parts.append(s3d.joint(dname, grp, on=s3d.bbox(counter, "+Y"), kind="prismatic", axis="Y", range=(0, 380)))

    return s3d.assembly("bank_teller_counter_3m", *parts)
