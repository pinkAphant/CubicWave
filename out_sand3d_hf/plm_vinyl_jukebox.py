"""Arched 1950s plum-lacquered jukebox with chrome pilasters, glowing neon arch, and slatted speaker grille."""
import sand3d as s3d

PLUM = ("glossy_plastic", "#591E48")
WALNUT = ("walnut", "#462A22")
CHROME = ("chrome", "#D8DEE6")
NEON_AMBER = ("light", "#FFBB55")
NEON_MAGENTA = ("light", "#D9569B")
GLASS = ("glass", "#DDF0F6")
VINYL = ("rubber", "#1E1D21")

BOX_W = 640
BOX_D = 420
BASE_H = 740


def build():
    parts = []
    # Base plinth
    plinth = s3d.at(s3d.material(s3d.box("jukebox_plinth", BOX_W + 24, BOX_D + 24, 56), *WALNUT), z=0)
    parts.append(plinth)

    # Lower cabinet with recessed speaker cavity
    body_raw = s3d.box("jukebox_body", BOX_W, BOX_D, BASE_H)
    spk_cut = s3d.at(s3d.box("speaker_recess_cut", 340, 60, 340), x=0, y=-BOX_D // 2 + 30, z=90)
    body = s3d.at(s3d.material(s3d.cut(body_raw, spk_cut), *PLUM), z=56)
    parts.append(body)

    # Speaker grille slats inside the recess (span 348mm to anchor in side walls)
    for i in range(6):
        slat = s3d.at(
            s3d.material(s3d.box(f"speaker_slat_{i}", 348, 16, 24), *CHROME),
            x=0, y=-BOX_D // 2 - 4, z=140 + i * 48
        )
        parts.append(slat)

    # Chrome side pilasters + neon light tubes
    for idx, sx in enumerate([-BOX_W // 2 + 36, BOX_W // 2 - 36]):
        pilaster = s3d.at(s3d.material(s3d.box(f"chrome_pilaster_{idx}", 44, 44, BASE_H - 20), *CHROME), x=sx, y=-BOX_D // 2 - 14, z=66)
        neon = s3d.at(s3d.material(s3d.box(f"neon_tube_{idx}", 22, 22, BASE_H - 60), *NEON_AMBER), x=sx, y=-BOX_D // 2 - 32, z=86)
        parts.extend([pilaster, neon])

    # Arched top crown + glass selector window + visible record stack
    arch_z = 56 + BASE_H
    with s3d.facets(12):
        arch_clean = s3d.at(
            s3d.material(s3d.wedge("jukebox_arch_crown", BOX_W - 16, BOX_D - 16, 240, top=360), *PLUM),
            x=0, y=0, z=arch_z
        )
        parts.append(arch_clean)

        # Neon arch rim
        neon_arch = s3d.at(
            s3d.at(s3d.material(s3d.torus("neon_arch_tube", BOX_W - 40, 26), *NEON_MAGENTA), rx=90),
            x=0, y=-BOX_D // 2 + 8, z=arch_z - (BOX_W - 40) // 2
        )
        torus_cut = s3d.at(s3d.box("torus_bottom_cut", BOX_W + 40, 80, BOX_W // 2), x=0, y=-BOX_D // 2, z=arch_z - BOX_W // 2)
        neon_arch_half = s3d.material(s3d.cut(neon_arch, torus_cut), *NEON_MAGENTA)
        parts.append(neon_arch_half)

        # Glass selector dome window & record inside
        record_disc = s3d.at(s3d.at(s3d.material(s3d.cylinder("selector_record", 200, 12), *VINYL), rx=90), x=0, y=-BOX_D // 2 + 6, z=arch_z - 10)
        glass_window = s3d.at(s3d.material(s3d.box("selector_glass_pane", 300, 8, 170), *GLASS), x=0, y=-BOX_D // 2 - 10, z=arch_z - 10)
        parts.extend([record_disc, glass_window])

    return s3d.assembly("plm_vinyl_jukebox", *parts)
