from Character import Character

class Shaman(Character):
    def check_basic_achievements(self) -> None:
        super().check_basic_achievements()

        count = 0;
        for action in self.get_actions():
            if action == 0:
                count += 1

        if count > 3:
            self.achievements.add("Support Pillar")

