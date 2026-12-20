"""420x380x980 mm brass tenor saxophone on velvet tripod stage stand seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#E2B644")
PEARL = ("ceramic", "#F4F0E8")
VELVET = ("velvet", "#2E1A47")
STAND_METAL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(10):
        # Velvet tripod stage stand seated at z=0
        for ang in (0, 120, 240):
            leg = s3d.at(
                s3d.material(s3d.box(f"stand_leg_{ang}", 22, 22, 220), *STAND_METAL),
                y=-110,
                z=0,
                rx=-24,
                rz=ang,
            )
            parts.append(leg)
        hub = s3d.at(s3d.material(s3d.cylinder("stand_hub", 56, 48), *VELVET), z=190)
        cradle = s3d.at(s3d.material(s3d.cylinder("stand_cradle", 44, 110), *VELVET), z=230)
        parts.extend([hub, cradle])

        # Swept brass tenor saxophone S-curve horn (z=260..980)
        with s3d.facets(8):
            bell = s3d.at(
                s3d.material(s3d.cone("sax_bell", 56, 170, d2=180), *BRASS),
                x=-110,
                y=-20,
                z=260,
                ry=-18,
            )
            bow = s3d.at(
                s3d.material(s3d.torus("sax_bow", 110, 34), *BRASS),
                x=-60,
                y=0,
                z=390,
                rx=90,
            )
            body = s3d.at(
                s3d.material(s3d.cylinder("sax_body", 46, 460), *BRASS),
                x=0,
                y=0,
                z=390,
            )
            neck = s3d.at(
                s3d.material(s3d.cone("sax_neck", 36, 150, d2=22), *BRASS),
                x=0,
                y=0,
                z=830,
                ry=38,
            )
            parts.extend([bell, bow, body, neck])

        # Pearl key pads along sax body
        for i in range(4):
            pad = s3d.at(
                s3d.material(s3d.box(f"key_pad_{i}", 26, 26, 26), *PEARL),
                x=-24,
                y=-18,
                z=480 + i * 82,
            )
            parts.append(pad)

    return s3d.assembly("wf_carnival_mg_jazz_sax_stand", *parts)
