"""Pink rubber whoopee cushion prank pad lying flat with wrinkled body and pinched blow-neck flap."""
import sand3d as s3d

PINK = ("rubber", "#E87A9A")
DARK_PINK = ("rubber", "#C95E7E")


def build():
    parts = []
    with s3d.facets(24):
        # Wrinkled circular body seated flush at z=0
        body = s3d.at(
            s3d.material(s3d.cylinder("cushion_body", 195, 12), *PINK),
            x=0,
            y=0,
            z=0,
        )
        parts.append(body)

        # Protruding pinched blow-neck flap on +Y edge
        flap = s3d.at(
            s3d.material(s3d.box("blow_neck_flap", 48, 36, 10), *DARK_PINK),
            x=0,
            y=108,
            z=0,
        )
        parts.append(flap)

    return s3d.assembly("whoopee_cushion_deflated", *parts)
