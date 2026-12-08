"""Twin-cone brass samba agogo bell on wooden cradle seated at z=0."""
import sand3d as s3d

WOOD = ("walnut", "#6E4222")
BRASS = ("brass", "#D8A84E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(8):
        # Wooden cradle base seated at z=0
        cradle = s3d.at(s3d.material(s3d.box("agogo_cradle", 240, 140, 24), *WOOD), z=0)
        parts.append(cradle)

        # U-bent chrome handle rising from cradle to z=360
        for side, sx in [("left", -104), ("right", 104)]:
            post = s3d.at(s3d.material(s3d.box(f"handle_post_{side}", 16, 16, 336), *CHROME), x=sx, z=24)
            parts.append(post)
        crossbar = s3d.at(s3d.material(s3d.box("handle_crossbar", 224, 16, 16), *CHROME), z=344)
        parts.append(crossbar)

        # Two unequal conical brass bells hanging from crossbar
        for side, sx, d_bot, d_top, h in [
            ("low", -56, 110, 44, 180),
            ("high", 56, 90, 36, 150),
        ]:
            bell = s3d.at(
                s3d.material(s3d.cone(f"agogo_bell_{side}", d_bot, h, d2=d_top), *BRASS),
                x=sx,
                z=164,
            )
            parts.append(bell)

        # Wooden striker mallet resting across cradle
        with s3d.facets(6):
            mallet = s3d.at(
                s3d.material(s3d.cylinder("striker_mallet", 24, 180), *WOOD),
                x=-90,
                y=-36,
                z=36,
                ry=90,
            )
            parts.append(mallet)

    return s3d.assembly("wf_carnival_rio_agogo_bell", *parts)
