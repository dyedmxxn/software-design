from typing import List, Set

class Character:
    def __init__(self, name: str, actions: List[int]):
        self.name = name
        self.__actions = actions
        self.achievements = set()

    def add_action(self, action: int) -> None:
        self.__actions.append(action)

    def get_actions(self) -> List[int]:
        return self.__actions

    def get_efficiency(self) -> int:
        sum_pos = 0
        sum_neg = 0
        for action in self.__actions:
            if action > 0:
                sum_pos += action
            if action < 0:
                sum_neg += action

        efficiency = sum_pos + sum_neg
        return efficiency

    def damage_dealt(self) -> int:
        return sum(damage for damage in self.__actions if damage > 0)

    def damage_received(self) -> int:
        return abs(sum(damage for damage in self.__actions if damage < 0))

    def check_basic_achievements(self) -> None:
        damage_dealt = self.damage_dealt()
        damage_received = self.damage_received()

        if damage_dealt > 50:
            self.achievements.add("Berserker")
        if damage_received > 20:
            self.achievements.add("Tank")
        if damage_received == 0:
            self.achievements.add("Lucky")

