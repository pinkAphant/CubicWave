"""kit_pitcher_water — faceted glass water pitcher with spout, water fill, and loop handle."""
import sand3d as s3d

GLASS = ("glass", "#CBE7ED")
WATER = ("water", "#7CC4DF")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("thick_glass_base", 132, 20), z=4)
        parts.append(s3d.material(base, *GLASS))
        body = s3d.at(s3d.cylinder("pitcher_body", 140, 240), z=0)
        body = s3d.shell(body, 10, open="+Z")
        parts.append(s3d.material(body, *GLASS))
        water = s3d.at(s3d.cylinder("cool_water_fill", 116, 150), z=10)
        parts.append(s3d.material(water, *WATER))
        spout = s3d.at(s3d.wedge("pouring_spout_lip", 30, 52, 26, top=0),
                       x=-70, z=214)
        parts.append(s3d.material(spout, *GLASS))
    with s3d.facets(8):
        stub_lo = s3d.at(s3d.cylinder("handle_lower_stub", 18, 76), x=70, z=90)
        stub_hi = s3d.at(s3d.cylinder("handle_upper_stub", 18, 24), x=70, z=166)
        bar = s3d.cylinder("handle_grip_bar", 18, 56)
        s3d.at(bar, x=53, z=166, ry=90)
        for h in (stub_lo, stub_hi, bar):
            parts.append(s3d.material(h, *GLASS))
    return s3d.assembly("kit_pitcher_water", *parts)
