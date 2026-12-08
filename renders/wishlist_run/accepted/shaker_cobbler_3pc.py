"""Polished chrome three-piece cobbler cocktail shaker seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C8D0D6")


def build():
    with s3d.facets(12):
        # Tapered tin body (d=92 at z=0, d=76 at z=148)
        body = s3d.material(
            s3d.at(s3d.cone("cobbler_body", 92, 148, d2=76), z=0),
            *CHROME,
        )

        # Built-in strainer shoulder (d=76 at z=148, d=64 at z=186)
        strainer = s3d.material(
            s3d.at(s3d.cone("strainer_shoulder", 76, 38, d2=64), z=148),
            *CHROME,
        )

        # Jigger cap (d=64 at z=186, d=52 at z=236)
        jigger = s3d.material(
            s3d.at(s3d.cone("jigger_cap", 64, 50, d2=52), z=186),
            *CHROME,
        )

    return s3d.assembly("shaker_cobbler_3pc", body, strainer, jigger)
