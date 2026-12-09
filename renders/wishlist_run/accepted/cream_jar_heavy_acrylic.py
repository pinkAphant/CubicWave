"""Heavy-walled frosted glass face-cream jar with thick cream core and chrome lid."""
import sand3d as s3d

GLASS = ("glass", "#F2ECE6")
CREAM = ("foam", "#F7F2E9")
CHROME = ("chrome", "#E2E6EC")


def build():
    with s3d.facets(24):
        jar = s3d.cylinder("frosted_glass_jar", 68, 42)
        jar = s3d.at(jar, z=0)
        jar = s3d.material(jar, *GLASS)

        cream = s3d.cylinder("cream_core", 52, 34)
        cream = s3d.at(cream, z=4)
        cream = s3d.material(cream, *CREAM)

        lid = s3d.cylinder("chrome_lid", 68, 16)
        lid = s3d.at(lid, z=42)
        lid = s3d.material(lid, *CHROME)

    return s3d.assembly("cream_jar_heavy_acrylic", jar, cream, lid)
