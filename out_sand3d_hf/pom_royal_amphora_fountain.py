"""Tiered stone and terracotta-crimson courtyard fountain with carved octagonal basin, amphora spout, and shimmering water disc."""
import sand3d as s3d

ROCK = ("rock", "#70747A")
CRIMSON = ("ceramic", "#9E2A36")
WATER = ("water", "#4AA8C8")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped stone octagonal plinth at z=0..80
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("fountain_plinth", 1200, 80), *ROCK),
                z=0,
            )
        )

        # Carved main basin with deep water cavity at z=80..380
        basin_outer = s3d.at(
            s3d.material(s3d.cylinder("fountain_basin", 1120, 300), *ROCK),
            z=80,
        )
        basin_cut = s3d.at(
            s3d.cylinder("fountain_basin_cavity", 960, 260),
            z=140,
        )
        parts.append(s3d.cut(basin_outer, basin_cut))

        # Water surface disc inside basin at z=280..300
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("basin_water_surface", 950, 20), *WATER),
                z=280,
            )
        )

        # Central pedestal column rising from basin floor at z=140..540
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("fountain_pedestal", 240, 400), *ROCK),
                z=140,
            )
        )

        # Upper crimson ceramic bowl at z=540..720
        upper_outer = s3d.at(
            s3d.material(s3d.cone("upper_amphora_bowl", 260, 180, d2=560), *CRIMSON),
            z=540,
        )
        upper_cut = s3d.at(
            s3d.cone("upper_bowl_cavity", 200, 160, d2=480),
            z=580,
        )
        parts.append(s3d.cut(upper_outer, upper_cut))

        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("upper_water_surface", 440, 18), *WATER),
                z=650,
            )
        )

        # Central pomegranate amphora finial & brass spout at z=580..980
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("amphora_neck", 110, 180), *CRIMSON),
                z=580,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("amphora_belly", 180), *CRIMSON),
                z=740,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cone("brass_spout_crown", 80, 90, d2=44), *BRASS),
                z=910,
            )
        )

    return s3d.assembly("pom_royal_amphora_fountain", *parts)
