# ==========================================================
# calorie.py
# ==========================================================

CALORIES = {

    "apple_pie": 296,
    "baby_back_ribs": 430,
    "baklava": 334,
    "beef_carpaccio": 120,
    "beef_tartare": 250,
    "beet_salad": 180,
    "beignets": 452,
    "bibimbap": 490,
    "bread_pudding": 320,
    "breakfast_burrito": 540,

    "bruschetta": 210,
    "caesar_salad": 180,
    "cannoli": 310,
    "caprese_salad": 220,
    "carrot_cake": 410,
    "ceviche": 190,
    "cheese_plate": 420,
    "cheesecake": 401,
    "chicken_curry": 350,
    "chicken_quesadilla": 500,

    "chicken_wings": 420,
    "chocolate_cake": 390,
    "chocolate_mousse": 330,
    "churros": 350,
    "clam_chowder": 250,
    "club_sandwich": 450,
    "crab_cakes": 290,
    "creme_brulee": 320,
    "croque_madame": 560,
    "cup_cakes": 305,

    "deviled_eggs": 190,
    "donuts": 452,
    "dumplings": 260,
    "edamame": 120,
    "eggs_benedict": 510,
    "escargots": 180,
    "falafel": 330,
    "filet_mignon": 420,
    "fish_and_chips": 585,
    "foie_gras": 460,

    "french_fries": 365,
    "french_onion_soup": 240,
    "french_toast": 310,
    "fried_calamari": 300,
    "fried_rice": 333,
    "frozen_yogurt": 220,
    "garlic_bread": 280,
    "gnocchi": 270,
    "greek_salad": 210,
    "grilled_cheese_sandwich": 410,

    "grilled_salmon": 367,
    "guacamole": 230,
    "gyoza": 270,
    "hamburger": 550,
    "hot_and_sour_soup": 180,
    "hot_dog": 470,
    "huevos_rancheros": 410,
    "hummus": 166,
    "ice_cream": 207,
    "lasagna": 420,

    "lobster_bisque": 280,
    "lobster_roll_sandwich": 460,
    "macaroni_and_cheese": 370,
    "macarons": 250,
    "miso_soup": 90,
    "mussels": 170,
    "nachos": 500,
    "omelette": 250,
    "onion_rings": 411,
    "oysters": 150,

    "pad_thai": 430,
    "paella": 380,
    "pancakes": 227,
    "panna_cotta": 290,
    "peking_duck": 480,
    "pho": 350,
    "pizza": 285,
    "pork_chop": 360,
    "poutine": 550,
    "prime_rib": 480,

    "pulled_pork_sandwich": 520,
    "ramen": 436,
    "ravioli": 300,
    "red_velvet_cake": 410,
    "risotto": 350,
    "samosa": 262,
    "sashimi": 180,
    "scallops": 190,
    "seaweed_salad": 90,
    "shrimp_and_grits": 420,

    "spaghetti_bolognese": 380,
    "spaghetti_carbonara": 420,
    "spring_rolls": 180,
    "steak": 430,
    "strawberry_shortcake": 350,
    "sushi": 250,
    "tacos": 310,
    "takoyaki": 280,
    "tiramisu": 430,
    "tuna_tartare": 210,

    "waffles": 291
}


def get_calories(food_name):
    """
    Returns estimated calories for a food item.
    """

    food_name = food_name.lower().strip()

    return CALORIES.get(food_name, "Unknown")