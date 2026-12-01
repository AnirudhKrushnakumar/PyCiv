import os
import time

terrain_types = {
    ".": {"name": "plains", "food": 4, "gold": 1},
    "T": {"name": "forest", "food": 2, "gold": 1},
    "^": {"name": "mountains", "food": 1, "gold": 3},
}

world_map = [[".", ".", "T", "^"], [".", "T", "T", "."], ["^", "^", ".", "."]]

factions = [
    {
        "name": "Acropolium",
        "code": "A",
        "color": "\033[91m",  # Red
        "pop": 100,
        "gold": 50,
        "food": 50,
        "territory": [(0, 0), (0, 1)],
    },
    {
        "name": "Drukher",
        "code": "D",
        "color": "\033[92m",  # Green
        "pop": 100,
        "gold": 50,
        "food": 50,
        "territory": [(2, 2), (2, 3)],
    },
]


def take_turn(factions, world_map):
    for f in factions:
        food_income = 0
        gold_income = 0

        for r, c in f["territory"]:
            tile_char = world_map[r][c]
            stats = terrain_types[tile_char]
            food_income += stats["food"]
            gold_income += stats["gold"]

        f["gold"] += gold_income
        f["food"] += food_income - (f["pop"] * 0.1)

        if f["food"] < 0:
            f["pop"] -= abs(f["food"]) * 2
            f["food"] = 0
        else:
            f["pop"] += food_income * 0.1


def show_game(turn, factions, world_map):
    os.system("cls" if os.name == "nt" else "clear")
    print(f"\n =-=-=-= Turn {turn} =-=-=-=")

    owners = {}
    for f in factions:
        for coord in f["territory"]:
            owners[coord] = f

    for r in range(len(world_map)):
        row_str = ""
        for c in range(len(world_map[0])):
            if (r, c) in owners:
                f = owners[(r, c)]
                row_str += f"{f['color']}{f['code']}\033[0m "
            else:
                row_str += f"{world_map[r][c]} "
        print(row_str)

    print("-" * 20)

    for f in factions:
        print(
            f"{f['color']}{f['name']}\033[0m | "
            f"Pop: {int(f['pop'])} | "
            f"Food: {round(f['food'], 1)} | "
            f"Gold: {f['gold']} | "
            f"Tiles: {len(f['territory'])}"
        )


for turn in range(1, 10):
    take_turn(factions, world_map)
    show_game(turn, factions, world_map)
    time.sleep(1.5)
