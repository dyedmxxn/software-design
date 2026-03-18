from typing import List, Dict

def achievements_update(char: List[Dict]) -> List[Dict]:
    if not char:
        return []

    for character in char:
        character.update({"Achievements": set()})

        if character.get("Damage dealt") > 50:
            character["Achievements"].add("Berserker")

        if  character.get("Damage received") > 20:
            character["Achievements"].add("Tank")

        if  character.get("Damage received") == 0:
            character["Achievements"].add("Lucky")

        if  character.get("MVP"):
            character["Achievements"].add("MVP")

    return char