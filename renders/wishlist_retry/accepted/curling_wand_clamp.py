"""Spring-clamp curling iron resting on its fold-out wire safety stand."""
import sand3d as s3d

HANDLE = ("plastic", "#2C3038")
BARREL = ("ceramic", "#D9889A")
CHROME = ("chrome", "#D4DAE0")
CLAMP = ("painted_metal", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(8):
        # Fold-out chrome wire safety stand seated at z=0
        for sx in (-100, 100):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{sx}", 10, 34), *CHROME), x=sx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_crossbar", 10, 200), *CHROME), x=-100, y=0, z=29, ry=90))

        # Main handle (x=-150..-20)
        parts.append(s3d.at(s3d.material(s3d.cylinder("curling_handle", 34, 130), *HANDLE), x=-150, y=0, z=38, ry=90))
        # Ceramic barrel (x=-20..+160)
        parts.append(s3d.at(s3d.material(s3d.cylinder("ceramic_barrel", 25, 180), *BARREL), x=-20, y=0, z=38, ry=90))
        # Rounded tip cap
        parts.append(s3d.at(s3d.material(s3d.sphere("barrel_tip", 25), *BARREL), x=160, y=0, z=38))

    # Spring clamp lever on top of handle
    parts.append(s3d.at(s3d.material(s3d.box("spring_clamp", 48, 16, 10), *CLAMP), x=-110, y=0, z=52))

    return s3d.assembly("curling_wand_clamp", *parts)
