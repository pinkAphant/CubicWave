"""Classic oval plastic disposable pocket lighter seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#e8382c")
CHROME = ("chrome", "#c0c8d0")
STEEL = ("steel", "#34383e")


def build():
    with s3d.facets(8):
        body = s3d.at(
            s3d.material(s3d.cylinder("lighter_body", 26, 58), *PLASTIC),
            z=0,
        )
        guard = s3d.at(
            s3d.material(s3d.cylinder("chrome_wind_guard", 26, 14), *CHROME),
            z=58,
        )
        chimney = s3d.at(
            s3d.material(s3d.cylinder("steel_chimney", 12, 10), *STEEL),
            z=72,
        )
        wheel = s3d.at(
            s3d.material(s3d.cylinder("spark_wheel", 10, 10), *STEEL),
            x=10,
            z=66,
            ry=90,
        )
        button = s3d.at(
            s3d.material(s3d.cylinder("gas_button", 10, 10), *PLASTIC),
            x=-10,
            z=66,
            ry=90,
        )

    return s3d.assembly("lighter_disposable_oval", body, guard, chimney, wheel, button)
