class Terrain:
    def __init__(self, food, gold, wood, stone, defense_bonus=1.0):
        self.food = food
        self.gold = gold
        self.wood = wood
        self.stone = stone
        self.defense_bonus = defense_bonus


terrain_data = {
    # Open Land Biomes
    "plains": Terrain(food=4, gold=1, wood=1, stone=1),
    "savanna": Terrain(food=3, gold=2, wood=1, stone=1, defense_bonus=1.1),
    "desert": Terrain(food=0, gold=3, wood=0, stone=2, defense_bonus=1.2),
    "tundra": Terrain(food=1, gold=1, wood=1, stone=2, defense_bonus=1.3),
    # Dense & Elevated Land Biomes
    "forest": Terrain(food=2, gold=1, wood=4, stone=1, defense_bonus=1.4),
    "jungle": Terrain(food=3, gold=1, wood=4, stone=0, defense_bonus=1.7),
    "swamp": Terrain(food=2, gold=1, wood=2, stone=0, defense_bonus=1.8),
    "mountains": Terrain(food=0, gold=3, wood=1, stone=5, defense_bonus=2.5),
    # Water & Coastal Biomes
    "coast": Terrain(food=3, gold=3, wood=0, stone=1, defense_bonus=1.5),
    "river": Terrain(food=4, gold=3, wood=1, stone=1, defense_bonus=1.6),
    "reef": Terrain(food=2, gold=2, wood=0, stone=1, defense_bonus=1.5),
    "ocean": Terrain(food=2, gold=2, wood=0, stone=0),
    "island": Terrain(food=3, gold=3, wood=2, stone=1, defense_bonus=2.2),
}
