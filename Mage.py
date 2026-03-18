from Character import Character

class Mage(Character):
    def check_basic_achievements(self) -> None:
        super().check_basic_achievements()

        if self.damage_dealt() > 100:
            self.achievements.add("You shall not pass!")
