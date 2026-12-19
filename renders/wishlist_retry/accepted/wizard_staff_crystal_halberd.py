"""Crystal Spell-Halberd Staff (260x120x1880mm) with crescent mana axe-blade."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
GLASS = ("glass", "#78E0FF")
GLOW = ("light", "#38C8FF")
DARK = ("steel", "#282E38")


def build():
    parts = []
    with s3d.facets(8):
        # Fluted chrome pole seated at z=0
        base_collar = s3d.at(s3d.material(s3d.cylinder("staff_base_collar", 64, 48), *CHROME), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("fluted_pole", 34, 1520), *CHROME), z=48)
        parts.extend([base_collar, pole])

        # Crescent glass mana axe-blade on side (-X)
        blade_arm = s3d.at(s3d.material(s3d.box("blade_arm", 110, 24, 36), *CHROME), x=-65, z=1420)
        blade_crescent = s3d.at(
            s3d.material(s3d.box("mana_axe_blade", 120, 16, 260), *GLASS),
            x=-110,
            z=1320,
        )
        parts.extend([blade_arm, blade_crescent])

        # Glowing spear finial at z=1880
        finial_collar = s3d.at(s3d.material(s3d.cylinder("finial_collar", 48, 44), *DARK), z=1568)
        spear_tip = s3d.at(s3d.material(s3d.cone("mana_spear_finial", 56, 268, d2=0), *GLOW), z=1612)
        parts.extend([finial_collar, spear_tip])

    return s3d.assembly("wizard_staff_crystal_halberd", *parts)
