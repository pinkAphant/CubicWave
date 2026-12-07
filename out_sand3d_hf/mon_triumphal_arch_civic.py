"""Grand civic triumphal arch spanning a 6000 mm roadway (9000x3000x8400 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#B4B6B2")
MARBLE = ("marble", "#EAE7DF")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Two massive marble-clad flank piers at x = +-3400 (2200 x 2800 x 5400 mm)
    for sx in (-1, 1):
        px = sx * 3400
        plinth = s3d.at(
            s3d.material(s3d.box(f"pier_plinth_{sx}", 2200, 3000, 520), *CONCRETE),
            x=px,
            y=0,
            z=0,
        )
        pier = s3d.at(
            s3d.material(s3d.box(f"flank_pier_{sx}", 2060, 2760, 5300), *MARBLE),
            x=px,
            y=0,
            z=510,
        )
        parts.extend([plinth, pier])

        # Twin engaged fluted columns per pier face (front & back)
        with s3d.facets(8):
            for sy in (-1, 1):
                for cx_off in (-620, 620):
                    col = s3d.at(
                        s3d.material(s3d.cylinder(f"engaged_col_{sx}_{sy}_{cx_off}", 320, 4800), *MARBLE),
                        x=px + cx_off,
                        y=sy * 1290,
                        z=520,
                    )
                    col_cap = s3d.at(
                        s3d.material(s3d.box(f"col_cap_{sx}_{sy}_{cx_off}", 420, 420, 240), *MARBLE),
                        x=px + cx_off,
                        y=sy * 1290,
                        z=5300,
                    )
                    parts.extend([col, col_cap])

        # Recessed relief niche pockets on outer sides
        niche_frame = s3d.at(
            s3d.material(s3d.box(f"relief_panel_{sx}", 1040, 2820, 1400), *CONCRETE),
            x=px,
            y=0,
            z=3400,
        )
        parts.append(niche_frame)

    # Central vaulted arch bridge (z = 3200 .. 5800) with 4600mm semicircular opening cut
    arch_block = s3d.at(
        s3d.material(s3d.box("arch_spandrel_block", 4800, 2680, 2600), *MARBLE),
        x=0,
        y=0,
        z=3200,
    )
    with s3d.facets(12):
        arch_cut = s3d.at(
            s3d.cylinder("arch_vault_cut", 4600, 2820),
            x=0,
            y=1410,
            z=3200,
            rx=90,
        )
        arch_spandrel = s3d.cut(arch_block, arch_cut)
    parts.append(arch_spandrel)

    # Keystone wedge
    keystone = s3d.at(
        s3d.material(s3d.box("keystone_wedge", 520, 2860, 680), *MARBLE),
        x=0,
        y=0,
        z=5180,
    )
    parts.append(keystone)

    # Protruding cornice ledge (z = 5800 .. 6300)
    cornice = s3d.at(
        s3d.material(s3d.box("cornice_ledge", 9000, 3000, 500), *MARBLE),
        x=0,
        y=0,
        z=5800,
    )
    # Inscribed concrete/marble attic parapet block (z = 6300 .. 7800)
    attic = s3d.at(
        s3d.material(s3d.box("attic_parapet", 8600, 2600, 1500), *CONCRETE),
        x=0,
        y=0,
        z=6290,
    )
    attic_tablet = s3d.at(
        s3d.material(s3d.box("inscription_tablet", 4200, 2680, 820), *MARBLE),
        x=0,
        y=0,
        z=6620,
    )
    parts.extend([cornice, attic, attic_tablet])

    # Brass civic wreath crest to z=8400
    with s3d.facets(10):
        wreath = s3d.at(
            s3d.material(s3d.torus("brass_civic_wreath", 520, 110), *BRASS),
            x=0,
            y=0,
            z=8101,
            rx=90,
        )
        crest_plinth = s3d.at(
            s3d.material(s3d.box("crest_plinth", 1400, 620, 160), *MARBLE),
            x=0,
            y=0,
            z=7780,
        )
        parts.extend([wreath, crest_plinth])

    return s3d.assembly("mon_triumphal_arch_civic", *parts)
