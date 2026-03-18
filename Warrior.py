from Character import Character

class Warrior(Character):
    def check_basic_achievements(self) -> None:
        super().check_basic_achievements()

        if self.damage_dealt() > 80:
            self.achievements.add("Rage Machine")