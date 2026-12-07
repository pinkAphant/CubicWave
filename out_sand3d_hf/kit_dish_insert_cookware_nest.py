"""kit_dish_insert_cookware_nest — open lower-shelf cookware nest, pans angled inward."""
import sand3d as s3d

DARK = ("steel", "#2D3035")
BRUSHED = ("brushed_steel", "#C8CDD3")
ENAMEL = ("painted_metal", "#C9342B")


def build():
    parts = []
    with s3d.facets(10):
        # heavy dark skillet on the left
        skillet = s3d.at(s3d.cone("skillet_pan", 200, 60, d2=240), x=-120, z=0)
        cav = s3d.at(s3d.cone("skillet_cavity", 176, 48, d2=216),
                     x=-120, z=10)
        skillet = s3d.cut(skillet, cav)
        parts.append(s3d.material(skillet, *DARK))
        # skillet handle angled inward (~38 deg in plan) toward the front
        sk_handle = s3d.box("skillet_handle", 220, 30, 14, )
        sk_handle = s3d.at(sk_handle, rz=-38)
        sk_handle = s3d.at(sk_handle, x=24, y=-163, z=32)
        parts.append(s3d.material(sk_handle, *DARK))
        # brushed saucepan nested squarely inside the skillet
        saucepan = s3d.at(s3d.cone("nested_saucepan", 150, 96, d2=170),
                          x=-120, z=14)
        sscav = s3d.at(s3d.cone("saucepan_cavity", 130, 84, d2=150),
                       x=-120, z=24)
        saucepan = s3d.cut(saucepan, sscav)
        parts.append(s3d.material(saucepan, *BRUSHED))
        ss_handle = s3d.box("saucepan_handle", 120, 24, 12)
        ss_handle = s3d.at(ss_handle, rz=-25)
        ss_handle = s3d.at(ss_handle, x=-10, y=-48, z=78)
        parts.append(s3d.material(ss_handle, *BRUSHED))
        # enameled soup pot on the right
        pot = s3d.at(s3d.cylinder("soup_pot_body", 220, 170), x=105, z=0)
        potcav = s3d.at(s3d.cylinder("soup_pot_cavity", 194, 160), x=105, z=10)
        pot = s3d.cut(pot, potcav)
        parts.append(s3d.material(pot, *ENAMEL))
        pot_rim = s3d.at(s3d.torus("soup_pot_rim", 212, 10), x=105, z=168)
        parts.append(s3d.material(pot_rim, *ENAMEL))
        for sx in (-1, 1):
            ear = s3d.box(f"pot_side_handle_{sx}", 36, 26, 16)
            ear = s3d.at(ear, x=105 + sx * 114, z=140)
            parts.append(s3d.material(ear, *ENAMEL))
    return s3d.assembly("kit_dish_insert_cookware_nest", *parts)
