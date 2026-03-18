import random
from typing import List, Dict
from collections import Counter
from pprint import pprint
from achievements import achievements_update
from reports import write_report

#global variables
DEFAULT_EVENT = 0

# create event list of random length with default values
event_count = random.randint(5, 15)
events = [DEFAULT_EVENT] * event_count

# determine random event boundaries and fill the list with actual data
event_lower_boundry = random.randint(-30, -5)
event_upper_boundry = random.randint(5, 30)
for i in range(event_count):
    events[i] = random.randint(event_lower_boundry, event_upper_boundry)
events.sort()

# list of characters
characters = [
    {"name": "Warrior", "actions": [25, -10, 0, 40, -5]},
    {"name": "Mage", "actions": [35, 0, -20, 50]},
    {"name": "Archer", "actions": [20, -5, 15, 0, 10]}
]

# text log
text_log = """
Player1 entered the dungeon.
Player1 attacked the enemy!
Enemy attacked Player1!
Player1 used healing potion.
Player1 defeated the enemy!
Player1 exited the dungeon.
"""

# ------------------ IMPLEMENTATION ------------------

# function to form report based on events list
def event_report(events_list: List[int]) -> Dict:
    if not events_list:
        return {}

    pos = 0
    neg =  0
    zero = 0
    for event in events_list:
        if event > 0:
            pos += 1
        elif event < 0:
            neg += 1
        else:
            zero += 1

    return {
        "Count": len(events_list),
        "Sum": sum(events_list),
        "Min": min(events_list),
        "Max": max(events_list),
        "Average": round(sum(events_list) / len(events_list), 2),
        "Positive": pos,
        "Negative": neg,
        "Zero": zero
    }

# function to form report based on text log
def text_log_report(log: str) -> Dict:
    if not log:
        return {}

    text_log = log.strip()

    #create words list
    words = text_log.lower().split()
    for i in range(len(words)):
        words[i] = words[i].strip(",.!?/0123456789") # clean all words of unnecessary characters

    words_counter = Counter(words)

    # determine the most frequent action
    most_frequent = 0
    most_frequent_event = None
    for key in words_counter:
        # since all actions are in past tense(attacked, blocked, used etc.) look for words that have "ed" at the end
        if (len(key) > 1) and (key[-1] == "d" and  key[-2] == "e") and (words_counter.get(key) > most_frequent):
            most_frequent = words_counter.get(key)
            most_frequent_event = key

    lines_list = text_log.split("\n")
    player_count = 0
    enemy_count = 0
    for line in lines_list:
        if line[0] == "P":
            player_count += 1
        elif line[0] == "E":
            enemy_count += 1

    no_spaces = text_log.lower().replace(" ", "")

    return {
        "Char count": len(no_spaces),
        "Word count": len(words),
        "Total lines count": len(lines_list),
        "Events for player": player_count,
        "Events for enemy": enemy_count,
        "Most frequent event": most_frequent_event
    }

#function to form report based on characters dict
def character_report(char: List[Dict]) -> List[Dict]:
    if not char:
        return []

    result = [] # list of characters with new keys(calculated based on old keys)

    for c in char:
        result.append(
            {
                "Name": c.get("name"),
                "Total score": sum(c.get("actions")),
                "Actions taken": len(c.get("actions")),
                "Avg score": sum(c.get("actions")) / len(c.get("actions")),
                "Damage dealt": sum(damage for damage in c.get("actions") if damage > 0),
                "Damage received": sum(damage for damage in c.get("actions") if damage < 0) * (-1),
            }
        )

    # find high score AKA score required to be MVP
    mvp_score = 0
    for char in result:
        if char.get("Avg score") > mvp_score:
            mvp_score = char.get("Avg score")

    # update every character's info to know who is MVP
    for char in result:
        if mvp_score == char.get("Avg score"):
            char.update({"MVP": True})
        else:
            char.update({"MVP": False})

    return result

#function to form final report
def final_report(events_list: List[int], log: str, char: List[Dict]) -> Dict:
    FE_report = event_report(events_list)
    FTL_report = text_log_report(log)
    FC_report = character_report(char)

    #Get MVPs name without any other unnecessary info
    MVP = None
    for char in FC_report:
        if char.get("MVP"):
            MVP = char.get("Name")

    return {
        "Events report": FE_report,
        "Text log report": FTL_report,
        "Character report": FC_report,
        "MVP": MVP
    }

if __name__ == '__main__':
    report = final_report(events, text_log, characters)
    char_data = report.get("Character report")
    achievements_update(char_data)
    pprint(report)

    char_list_OWA = []
    for char in char_data:
        if len(char.get("Achievements")) != 0:
            char_list_OWA.append(char)

    char_list_OWA.sort(key=lambda x: x["Achievements"], reverse=True)

    write_report(char_list_OWA, "session_result.txt")