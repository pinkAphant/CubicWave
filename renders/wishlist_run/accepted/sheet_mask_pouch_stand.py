"""sheet_mask_pouch_stand — 118x36x158 mm foil-pouch sheet mask packet standing upright in a slotted oak bathroom counter holder."""
import sand3d as s3d

OAK = ("oak", "#9A6E42")
FOIL = ("brushed_steel", "#E8DCE4")
TEAR = ("brushed_steel", "#C8BCC6")


def build():
    parts = []
    # oak counter holder: 118 x 36 x 24 with a real slot cavity
    holder = s3d.at(s3d.material(s3d.box("holder_block", 118, 36, 24), *OAK), z=0)
    slot = s3d.at(s3d.box("holder_slot", 100, 12, 20), z=8)
    parts.append(s3d.cut(holder, slot))

    # foil pouch standing upright, seated on the slot floor
    pouch = s3d.at(s3d.material(s3d.box("foil_pouch", 100, 10, 134), *FOIL), z=8)
    parts.append(pouch)

    # crimped top seal bar + tear notch tab
    seal = s3d.at(s3d.material(s3d.box("top_seal_bar", 100, 12, 16), *TEAR), z=142)
    parts.append(seal)
    tab = s3d.at(s3d.material(s3d.box("tear_tab", 16, 12, 12), *TEAR), x=42, z=146)
    parts.append(tab)

    return s3d.assembly("sheet_mask_pouch_stand", *parts)
