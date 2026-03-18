from Character import Character

class Mage(Character):
    def check_basic_achievements(self) -> None:
        super().check_basic_achievements()

        damage_dealt = sum(damage for damage in self.get_actions() if damage > 0)

        if damage_dealt > 100:
            self.achievements.add("You shall not pass!")
