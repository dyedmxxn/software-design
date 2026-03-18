from typing import List, Dict

def write_report(char: List[Dict], file_path: str) -> None:
    with open(file_path, "w") as file:
        file.write("    --- GAME SESSION REPORT ---\n")

        for character in char:

            if character.get("Damage received") < 30:
                is_alive = "Alive"
            else:
                is_alive = "Dead"

            if len(character.get("Achievements")) != 0:
                achievements_str = ", ".join(character.get("Achievements"))
            else:
                achievements_str = "None"

            char_result = f"""
=====================================
Character: {character.get("Name")}
Status: {is_alive}
Achievements: {achievements_str}
Efficiency: {character.get("Total score")}
=====================================
            """
            file.write(char_result)

        ascii = """
*Dice roll* - 1: Absolute failure!
  ⣠⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⣼⡟⠉⠉⠀⠀⠀⠀ ⢀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⢿⣇⠀⠀⠀⠀ ⣠⣶⣿⠿⣿⣿⡿⣷⡀⠸⣿⣶⡀⠀⠀⠀⠀⠀
  ⠘⢿⣆⠀⣠⣾⣿⣿⣿⣶⣿⣿⣶⣿⠁⠀⣠⣿⡇⠀⠀⠀⠀⠀
⠀⠀ ⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢛⣁⣤⣴⣿⠟⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠋⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣿⣿⡟⠉⠉⠀⠀⠈⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢸⣿⣿⠁⠀⠀⠀⠀⠀⢻⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣾⣿⠇⠀⠀⠀⠀⠀⠀⠀⢿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠹⢿⠁⠀⠀⠀⠀⠀⠀ ⠸⣿⣶⡄
            """
        file.write(ascii)