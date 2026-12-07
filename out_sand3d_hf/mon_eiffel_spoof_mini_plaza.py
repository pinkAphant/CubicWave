"""mon_eiffel_spoof_mini_plaza — 1800x1800x5200 mm roadside miniature Eiffel Tower spoof.

Four angled 60x60 steel corner legs on a concrete pad with tie bands at z=1600,
2900, 4100, diagonal X-brace struts in each tier, a railed mid-platform, and a
glowing beacon capped by a short spire.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#84847d")
RUST = ("painted_metal", "#7a4a28")
STEEL = ("steel", "#4c525a")
GLOW = ("light", "#ffcf7a")

# tier corner offsets (half-spread) at each band height
T0, T1, T2, T3 = 780, 300, 170, 70
Z0, Z1, Z2, Z3 = 180, 1600, 2900, 4100


def _leg(name, x0, y0, z0, x1, y1, z1, w=60):
    return s3d.loft(
        name,
        s3d.at(s3d.rect(w, w), x=x0, y=y0, z=z0),
        s3d.at(s3d.rect(w, w), x=x1, y=y1, z=z1),
    )


def _band(name, half, z):
    outer = s3d.at(s3d.box(f"{name}_outer", half * 2 + 60, half * 2 + 60, 60), z=z - 30)
    inner = s3d.at(s3d.box(f"{name}_inner", half * 2 - 60, half * 2 - 60, 100), z=z - 50)
    return s3d.cut(outer, inner)


def build():
    pad = s3d.material(s3d.at(s3d.box("monument_pad", 1800, 1800, 180), z=0), *CONCRETE)
    parts = [pad]

    legs, braces = [], []
    tiers = [(T0, Z0, T1, Z1), (T1, Z1, T2, Z2), (T2, Z2, T3, Z3)]
    for ti, (ha, za, hb, zb) in enumerate(tiers):
        for sx in (-1, 1):
            for sy in (-1, 1):
                legs.append(_leg(f"leg_t{ti}_{sx}_{sy}", sx * ha, sy * ha, za, sx * hb, sy * hb, zb))
        # X-brace struts on all four faces of the tier
        for face, (fx, fy) in enumerate(((0, 1), (0, -1), (1, 0), (-1, 0))):
            if fx == 0:
                a = [(-ha, fy * ha, za + 40), (hb, fy * hb, zb - 40)]
                b = [(ha, fy * (ha + 14), za + 40), (-hb, fy * (hb + 14), zb - 40)]
            else:
                a = [(fx * ha, -ha, za + 40), (fx * hb, hb, zb - 40)]
                b = [(fx * (ha + 14), ha, za + 40), (fx * (hb + 14), -hb, zb - 40)]
            with s3d.facets(6):
                wa = s3d.wire(f"brace_t{ti}_f{face}_a", a, 26)
                wb = s3d.wire(f"brace_t{ti}_f{face}_b", b, 26)
            braces += [wa, wb]

    for nm, half, zb in (("band_1600", T1, Z1), ("band_2900", T2, Z2), ("band_4100", T3, Z3)):
        parts.append(s3d.material(_band(nm, half, zb), *RUST))

    parts += [s3d.material(l, *RUST) for l in legs]
    parts += [s3d.material(b, *RUST) for b in braces]

    # mid-platform with low rail at z=1600
    deck = s3d.material(s3d.at(s3d.box("mid_platform", 700, 700, 50), z=1630), *STEEL)
    rails = []
    for i, (rx, ry, w, d, rz) in enumerate(((0, 330, 700, 24, 1756), (0, -330, 700, 24, 1756),
                                            (330, 0, 24, 660, 1742), (-330, 0, 24, 660, 1742))):
        r = s3d.at(s3d.box(f"platform_rail_{i}", w, d, 24), x=rx, y=ry, z=rz)
        rails.append(s3d.material(r, *RUST))
    for i, (px, py) in enumerate(((350, 350), (350, -350), (-350, 350), (-350, -350))):
        p = s3d.at(s3d.box(f"rail_post_{i}", 24, 24, 130), x=px, y=py, z=1680)
        rails.append(s3d.material(p, *RUST))
    parts += [deck, *rails]

    # upper mast, glowing beacon, and short spire to z=5200
    mast = _leg("upper_mast", 0, 0, Z3, 0, 0, 5000, w=120)
    parts.append(s3d.material(mast, *RUST))
    with s3d.facets(10):
        beacon = s3d.material(s3d.at(s3d.sphere("beacon_bulb", 150), z=4970), *GLOW)
        spire = s3d.material(s3d.at(s3d.cone("spire_tip", 90, 100, d2=20), z=5100), *RUST)
    parts += [beacon, spire]

    return s3d.assembly("mon_eiffel_spoof_mini_plaza", *parts)
