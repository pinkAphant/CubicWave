"""Clear apothecary jar holding Y-shaped floss picks and a tongue scraper."""
import sand3d as s3d

GLASS = ("glass", "#EAF5FA")
OAK = ("oak", "#9A6E42")
CHROME = ("chrome", "#D6DCE2")


def build():
    with s3d.facets(8):
        jar = s3d.at(s3d.material(s3d.cylinder("open_apothecary_jar", 74, 94), *GLASS), z=0)
        cavity = s3d.at(s3d.cylinder("jar_cavity_tool", 62, 88), z=10)
        jar = s3d.cut(jar, cavity)
        lid = s3d.at(s3d.material(s3d.cylinder("oak_apothecary_lid", 74, 18), *OAK), z=94)
    picks = []
    for i, x in enumerate((-12, 0, 12)):
        picks.append(s3d.at(s3d.material(s3d.box(f"y_floss_pick_stem_{i}", 10, 10, 30), *OAK), x=x, z=10))
        picks.append(s3d.at(s3d.material(s3d.box(f"y_floss_pick_fork_{i}", 10, 10, 16), *OAK), x=x, z=40))
    scraper = s3d.at(s3d.material(s3d.box("chrome_tongue_scraper", 10, 10, 62), *CHROME), x=20, z=10)
    return s3d.assembly("floss_pick_scraper_jar", jar, lid, *picks, scraper)
