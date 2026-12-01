terrain_symbols = {
    "plains": ".",
    "savanna": "v",
    "desert": "d",
    "tundra": "*",
    "forest": "f",
    "jungle": "j",
    "swamp": "s",
    "mountains": "^",
    "coast": ",",
    "river": "=",
    "reef": "%",
    "ocean": "~",
    "island": "o",
}


def render_map(world, factions):
    owners = {coord: f for f in factions for coord in f.territory}

    for r in range(world.rows):
        row_str = ""
        for c in range(world.cols):
            if (r, c) in owners:
                f = owners[(r, c)]
                row_str += f"{f.color}{f.code}\033[0m "
            else:
                biome = world.get_terrain(r, c)
                symbol = terrain_symbols.get(biome, "?")
                row_str += f"\033[90m{symbol}\033[0m "
        print(row_str)


def render_faction_stats(factions):
    for f in factions:
        if not f.is_alive():
            print(f"\n\033[90m{f.name} ({f.code}) - [ELIMINATED]\033[0m")
            continue

        focus_display = f.focus_territory or (
            "Nomadic (All)" if f.is_nomadic else "None"
        )
        res_display = ", ".join(
            f"{k.capitalize()}: {round(v, 1)}" for k, v in f.resources.items()
        )
        diplo_display = (
            ", ".join(f"{code}: {status}" for code, status in f.diplomacy.items())
            or "None"
        )

        print(
            f"\n{f.color}{f.name} ({f.code})\033[0m | Pop: {int(f.population)} | Tiles: {len(f.territory)} | Capital: {f.capital}"
        )
        print(f"  Resources: {res_display}")
        print(f"  Focus: {focus_display} | Diplomacy: {diplo_display}")


season_colors = {
    "Spring": "\033[92m",
    "Summer": "\033[93m",
    "Autumn": "\033[33m",
    "Winter": "\033[96m",
}


def render_turn_header(turn, season):
    s_color = season_colors.get(season, "")
    print("\n" + "=" * 45)
    print(f"  Turn {turn}  |  Season: {s_color}{season}\033[0m")
    print("=" * 45)


def render_log(messages):
    print("\n=-= Turn Events =-=")
    if not messages:
        print("  Quiet turn. No major events.")
        return

    for msg in messages:
        print(f"  • {msg}")


def render_winner(winner):
    print("\n" + "*" * 45)
    if winner:
        print(f"  Victory: {winner.color}{winner.name}\033[0m dominates the world!")
    else:
        print("  Game Over: All civilizations have perished.")
    print("*" * 45)


def render_legend():
    items = [
        f"\033[90m{sym}\033[0m={biome:<10}" for biome, sym in terrain_symbols.items()
    ]
    print("\n--- Terrain Legend ---")
    for i in range(0, len(items), 4):
        print("  " + " ".join(items[i : i + 4]))
