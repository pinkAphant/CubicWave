"""Complete docked VR headset and twin motion controllers on walnut-and-steel cradle."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4527")
STEEL = ("brushed_steel", "#C4C9CF")
WHITE = ("glossy_plastic", "#EFF1F5")
FOAM = ("foam", "#202328")
CYAN = ("light", "#38D9F5")


def build():
    # Unified walnut and brushed_steel charging cradle slab (280 x 260 x 24 mm at z=0)
    walnut_base = s3d.at(s3d.material(s3d.box("walnut_cradle_base", 280, 260, 16), *WALNUT), z=0)
    steel_deck = s3d.at(s3d.material(s3d.box("steel_cradle_deck", 264, 244, 12), *STEEL), z=12)
    parts = [walnut_base, steel_deck]

    # Central angled visor stand + glossy white VR headset + black foam cushion (reaching z=168)
    visor_post = s3d.at(s3d.material(s3d.box("visor_stand_post", 56, 48, 72), *STEEL), y=24, z=24)
    visor_body = s3d.at(s3d.material(s3d.box("vr_headset_visor", 172, 92, 82), *WHITE), y=10, z=86)
    foam_pad = s3d.at(s3d.material(s3d.box("vr_foam_cushion", 156, 30, 72), *FOAM), y=58, z=90)
    strap_arc = s3d.at(s3d.material(s3d.box("vr_head_strap", 148, 86, 18), *FOAM), y=56, z=120)
    parts.extend([visor_post, visor_body, foam_pad, strap_arc])

    # Left & right ringed VR motion controllers + glowing cyan charge indicators
    with s3d.facets(12):
        for side, cx in [("l", -98), ("r", 98)]:
            cradle = s3d.at(s3d.material(s3d.box(f"ctrl_cradle_{side}", 48, 64, 20), *STEEL), x=cx, y=-54, z=24)
            grip = s3d.at(s3d.material(s3d.cylinder(f"ctrl_grip_{side}", 32, 90), *WHITE), x=cx, y=-54, z=36, rx=16)
            ring = s3d.at(s3d.material(s3d.tube(f"ctrl_ring_{side}", 82, 62, 16), *WHITE), x=cx, y=-64, z=96, rx=-25)
            led = s3d.at(s3d.material(s3d.box(f"cyan_led_{side}", 18, 12, 10), *CYAN), x=cx, y=-92, z=28)
            parts.extend([cradle, grip, ring, led])

    return s3d.assembly("tech_vr_kit_docked", *parts)
