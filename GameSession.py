from typing import List
from Character import Character

class GameSession:
    def __init__(self, session_name: str):
        self.session_name = session_name
        self.participants = []

    def add_participant(self, char: Character) -> None:
        self.participants.append(char)

    def assign_mvp(self) -> None:
        mvp_score = 0
        for char in self.participants:
            if char.get_efficiency() > mvp_score:
                mvp_score = char.get_efficiency()

        for char in self.participants:
            if char.get_efficiency() == mvp_score:
                char.achievements.add("MVP")

    def generate_report(self, filename: str) -> None:
        sorted_characters = sorted(self.participants, key=lambda x: x.achievements, reverse=True)

        with open(filename, "w") as file:
            file.write(f"    --- {self.session_name} REPORT ---\n")
            for character in sorted_characters:

                if character.damage_received() < 30:
                    is_alive = "Alive"
                else:
                    is_alive = "Dead"

                if len(character.achievements) != 0:
                    achievements_str = ", ".join(character.achievements)
                else:
                    achievements_str = "None"

                char_result = f"""
=====================================
Character: {character.name}
Status: {is_alive}
Achievements: {achievements_str}
Efficiency: {character.get_efficiency()}
=====================================
"""
                file.write(char_result)

            ascii = """
*Dice roll* - 1: Absolute failure!
 ⣠⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣼⡟⠉⠉⠀⠀⠀⠀ ⢀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢿⣇⠀⠀⠀⠀ ⣠⣶⣿⠿⣿⣿⡿⣷⡀⠸⣿⣶⡀⠀⠀⠀⠀⠀
 ⠘⢿⣆⠀⣠⣾⣿⣿⣿⣶⣿⣿⣶⣿⠁⠀⣠⣿⡇⠀⠀⠀⠀⠀
  ⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢛⣁⣤⣴⣿⠟⠁⠀⠀⠀⠀⠀
   ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠋⠁⠀⠀⠀⠀⠀⠀⠀
  ⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
  ⣿⣿⡟⠉⠉⠀⠀⠈⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⢸⣿⣿⠁⠀⠀⠀⠀⠀⢻⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⣾⣿⠇⠀⠀⠀⠀⠀⠀⠀⢿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⠹⢿⠁⠀⠀⠀⠀⠀⠀ ⠸⣿⣶⡄
"""
            file.write(ascii)