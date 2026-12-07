"""Retro 1970s groovy lava lamp (120 mm dia x 420 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#D0D5DC")
GLASS = ("glass", "#D5B8EC")
WAX = ("light", "#FF42A8")


def build():
    parts = []
    with s3d.facets(10):
        # flared spun-aluminium base cone z=0..115 (closed profile)
        base_prof = s3d.poly([(42, 0), (62, 40), (54, 80), (48, 115), (30, 115), (36, 50), (30, 0)])
        base = s3d.revolve("flared_base_cone", base_prof)
        parts.append(s3d.material(base, *ALU))
        # tall tapered purple-tinted glass vessel (closed wall profile)
        vessel_prof = s3d.poly([(40, 108), (48, 160), (42, 330), (30, 360), (34, 160), (34, 108)])
        vessel = s3d.revolve("tapered_glass_vessel", vessel_prof)
        parts.append(s3d.material(vessel, *GLASS))
        # matching brushed aluminium cap cone z=360..420 (closed profile)
        cap_prof = s3d.poly([(38, 356), (46, 385), (52, 405), (40, 420), (28, 420), (34, 385), (30, 360)])
        cap = s3d.revolve("brushed_alu_cap", cap_prof)
        parts.append(s3d.material(cap, *ALU))
    with s3d.facets(8):
        # glowing neon-magenta wax column anchored to base, reaching the cap
        wax1 = s3d.at(s3d.sphere("wax_bulb_bottom", 64), z=100)
        parts.append(s3d.material(wax1, *WAX))
        stem = s3d.at(s3d.cylinder("wax_stem", 28, 230), z=130)
        parts.append(s3d.material(stem, *WAX))
        wax3 = s3d.at(s3d.sphere("wax_bulb_top", 42), z=324)
        parts.append(s3d.material(wax3, *WAX))
        stem2 = s3d.at(s3d.cylinder("wax_neck", 60, 40), z=340)
        parts.append(s3d.material(stem2, *WAX))
    return s3d.assembly("decor_lava_lamp", *parts)
