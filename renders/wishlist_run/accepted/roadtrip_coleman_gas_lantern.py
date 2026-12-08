"""Classic green dual-mantle camp lantern with glowing glass globe and wire bail."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E6B42")
GLASS = ("glass", "#D8F4FA")
MANTLE = ("light", "#FFE89A")
WIRE = ("steel", "#3A3F45")

WIDTH = 180
DEPTH = 180
HEIGHT = 360


def build():
    parts = []
    with s3d.facets(12):
        # Lower fuel fount base (z=0..64)
        fount = s3d.at(
            s3d.material(s3d.cone("lantern_fuel_fount", 180, 64, d2=148), *GREEN),
            z=0,
        )
        # Central glass globe (z=64..220)
        globe = s3d.at(
            s3d.material(s3d.cylinder("lantern_glass_globe", 124, 156), *GLASS),
            z=64,
        )
        # Glowing dual-mantle burner core (z=64..140)
        mantle = s3d.at(
            s3d.material(s3d.cylinder("lantern_glowing_mantle", 64, 76), *MANTLE),
            z=64,
        )
        # Upper ventilator hood (z=220..280)
        hood = s3d.at(
            s3d.material(s3d.cone("lantern_ventilator_hood", 148, 60, d2=96), *GREEN),
            z=220,
        )
        # Top vent cap (z=280..300)
        cap = s3d.at(
            s3d.material(s3d.cylinder("lantern_vent_cap", 104, 20), *GREEN),
            z=280,
        )
        parts.extend([fount, globe, mantle, hood, cap])

    # 4 vertical protective wire cage bars (z=64..220)
    with s3d.facets(6):
        for i, (bx, by) in enumerate([(56, 0), (-56, 0), (0, 56), (0, -56)]):
            bar = s3d.at(
                s3d.material(s3d.cylinder(f"lantern_cage_bar_{i}", 10, 156), *WIRE),
                x=bx,
                y=by,
                z=64,
            )
            parts.append(bar)

    # Arched wire bail handle (z=300..360)
    with s3d.facets(6):
        for side, sx in [("left", -68), ("right", 68)]:
            strut = s3d.at(
                s3d.material(s3d.cylinder(f"lantern_bail_strut_{side}", 10, 44), *WIRE),
                x=sx,
                z=300,
            )
            parts.append(strut)
        bail_top = s3d.at(
            s3d.material(s3d.cylinder("lantern_bail_top", 10, 146), *WIRE),
            x=-73,
            z=350,
            ry=90,
        )
        parts.append(bail_top)

    return s3d.assembly("roadtrip_coleman_gas_lantern", *parts)
