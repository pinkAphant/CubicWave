"""22-inch enameled black charcoal kettle barbecue grill on tripod legs."""
import sand3d as s3d

ENAMEL = ("glossy_plastic", "#1E2024")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#23262C")
STEEL = ("brushed_steel", "#AEB6C0")


def build():
    parts = []
    with s3d.facets(12):
        # Two rubber wheels seated at z=0
        for side, wx in [("left", -290), ("right", 290)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"kettle_wheel_{side}", 180, 44), *RUBBER),
                x=wx,
                y=120,
                z=90,
                ry=90,
            )
            parts.append(wheel)

        # Central tripod stand column & lower ash catcher bowl
        stand_col = s3d.at(
            s3d.material(s3d.cylinder("kettle_stand_column", 48, 420), *STEEL),
            x=0,
            y=0,
            z=120,
        )
        ash_catcher = s3d.at(
            s3d.material(s3d.cylinder("kettle_ash_catcher", 220, 48), *CHROME),
            x=0,
            y=0,
            z=180,
        )
        parts.extend([stand_col, ash_catcher])

        # Hemispherical charcoal bowl (z=520..720)
        bowl_outer = s3d.at(
            s3d.material(s3d.sphere("kettle_bowl_outer", 560), *ENAMEL),
            x=0,
            y=0,
            z=520,
        )
        bowl_cut = s3d.at(
            s3d.box("kettle_bowl_cut", 600, 600, 300),
            x=0,
            y=0,
            z=720,
        )
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.append(bowl)

        # Chrome cooking grate at z=720..736
        grate = s3d.at(
            s3d.material(s3d.cylinder("kettle_chrome_grate", 540, 16), *CHROME),
            x=0,
            y=0,
            z=720,
        )
        parts.append(grate)

        # Domed enameled lid (z=736..960) + chrome handle reaching z=980
        lid_outer = s3d.at(
            s3d.material(s3d.sphere("kettle_lid_outer", 560), *ENAMEL),
            x=0,
            y=0,
            z=736,
        )
        lid_cut = s3d.at(
            s3d.box("kettle_lid_cut", 600, 600, 300),
            x=0,
            y=0,
            z=436,
        )
        lid = s3d.cut(lid_outer, lid_cut)
        lid_handle = s3d.at(
            s3d.material(s3d.box("kettle_lid_handle", 120, 36, 24), *CHROME),
            x=0,
            y=0,
            z=956,
        )
        parts.extend([lid, lid_handle])

    return s3d.assembly("cozy_charcoal_kettle_grill_22", *parts)
