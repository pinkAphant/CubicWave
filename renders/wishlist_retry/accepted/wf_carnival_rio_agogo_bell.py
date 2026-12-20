"""Twin-cone brass samba agogo bell on wooden cradle with U-bent chrome handle."""
import sand3d as s3d

WOOD = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Wooden cradle base seated at z=0
    cradle = s3d.at(s3d.material(s3d.box("agogo_cradle", 240, 140, 24), *WOOD), z=0)
    parts.append(cradle)

    # U-bent chrome handle rising from cradle to z=360
    with s3d.facets(8):
        for side, sx in [("left", -104), ("right", 104)]:
            post = s3d.at(
                s3d.material(s3d.cylinder(f"handle_post_{side}", 16, 344), *CHROME),
                x=sx,
                z=20,
            )
            parts.append(post)
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("handle_crossbar", 16, 224), *CHROME),
            x=-112,
            z=352,
            ry=90,
        )
        parts.append(crossbar)

    with s3d.facets(8):
        # Two unequal conical brass bells suspended from crossbar
        for name, bx, d_bot, d_top, h in [
            ("bell_low", -48, 110, 44, 180),
            ("bell_high", 48, 92, 36, 150),
        ]:
            bell = s3d.at(
                s3d.material(s3d.cone(name, d_bot, h, d2=d_top), *BRASS),
                x=bx,
                z=170,
            )
            parts.append(bell)

    # Wooden striker resting across cradle
    striker = s3d.at(
        s3d.material(s3d.box("wooden_striker", 180, 18, 18), *WOOD),
        z=24,
    )
    parts.append(striker)

    return s3d.assembly("wf_carnival_rio_agogo_bell", *parts)
