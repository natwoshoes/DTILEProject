import json
import datetime as dt
import random

# --------- CONFIG ---------
START_DATE = dt.date(2025, 11, 17)  # first day in the mock week
NUM_DAYS = 7
OUTPUT_FILE = "nutridtile_mock_week.txt"

# Dining halls and cafés
DINING_HALLS = [
    ("maseeh", "Maseeh Dining"),
    ("baker", "Baker Dining"),
    ("mccormick", "McCormick Dining"),
    ("new_vassar", "New Vassar Dining"),
    ("next_house", "Next House Dining"),
    ("simmons", "Simmons Dining"),
]

CAFES = [
    ("forbes", "Forbes Family Café"),
    ("stata", "Stata Café"),
    ("koch", "Koch Café"),
    ("stud20", "Student Center — 2nd Floor Food Court"),
]

# Fixed times for all locations
MEAL_SLOTS = {
    "breakfast": ("07:00", "10:00"),
    "lunch": ("11:00", "14:00"),
    "dinner": ("17:00", "20:00"),
}

# --------- MENU POOLS (10 items each) ---------
BREAKFAST_POOL = [
    {
        "name": "Scrambled Eggs & Potatoes",
        "description": "Cage-free scrambled eggs with herbs and roasted breakfast potatoes.",
        "tags": ["vegetarian", "gluten-free", "halal"],
        "allergens": ["egg"],
        "nutrition": {"calories": 220, "protein_g": 14},
    },
    {
        "name": "Steel-Cut Oatmeal",
        "description": "Steel-cut oats with fruit, seeds, and brown sugar.",
        "tags": ["vegan", "vegetarian", "dairy-free"],
        "allergens": [],
        "nutrition": {"calories": 240, "protein_g": 8},
    },
    {
        "name": "Vegan Breakfast Hash",
        "description": "Potatoes, peppers, onions, and seasoned tofu scramble.",
        "tags": ["vegan", "vegetarian", "gluten-free", "dairy-free"],
        "allergens": ["soy"],
        "nutrition": {"calories": 300, "protein_g": 16},
    },
    {
        "name": "Greek Yogurt Parfait",
        "description": "Greek yogurt layered with berries and nut granola.",
        "tags": ["vegetarian"],
        "allergens": ["dairy", "tree nuts"],
        "nutrition": {"calories": 260, "protein_g": 15},
    },
    {
        "name": "Gluten-Free Pancakes",
        "description": "Fluffy gluten-free pancakes with maple syrup.",
        "tags": ["vegetarian", "gluten-free"],
        "allergens": ["egg", "dairy"],
        "nutrition": {"calories": 320, "protein_g": 10},
    },
    {
        "name": "Halal Turkey Sausage & Eggs",
        "description": "Halal turkey sausage links with scrambled eggs.",
        "tags": ["gluten-free", "halal"],
        "allergens": ["egg"],
        "nutrition": {"calories": 340, "protein_g": 24},
    },
    {
        "name": "Kosher Veggie Omelet",
        "description": "Three-egg omelet with peppers, onions, and mushrooms.",
        "tags": ["vegetarian", "gluten-free", "kosher"],
        "allergens": ["egg"],
        "nutrition": {"calories": 310, "protein_g": 20},
    },
    {
        "name": "Nut-Free Banana Muffin",
        "description": "House-baked banana muffin made without nuts.",
        "tags": ["vegetarian", "nut-free"],
        "allergens": ["wheat", "egg", "dairy"],
        "nutrition": {"calories": 280, "protein_g": 6},
    },
    {
        "name": "Avocado Toast",
        "description": "Smashed avocado on whole-grain toast.",
        "tags": ["vegan", "vegetarian"],
        "allergens": ["wheat"],
        "nutrition": {"calories": 300, "protein_g": 8},
    },
    {
        "name": "Tofu Breakfast Bowl",
        "description": "Tofu, brown rice, spinach, and salsa.",
        "tags": ["vegan", "vegetarian", "gluten-free", "dairy-free"],
        "allergens": ["soy"],
        "nutrition": {"calories": 350, "protein_g": 18},
    },
]

LUNCH_POOL = [
    {
        "name": "Grilled Chicken Grain Bowl",
        "description": "Herb grilled chicken, quinoa, roasted veggies, tahini drizzle.",
        "tags": ["gluten-free", "halal"],
        "allergens": ["sesame"],
        "nutrition": {"calories": 520, "protein_g": 38},
    },
    {
        "name": "Chana Masala with Brown Rice",
        "description": "Spiced chickpeas with turmeric rice and cilantro.",
        "tags": ["vegan", "vegetarian", "dairy-free"],
        "allergens": [],
        "nutrition": {"calories": 480, "protein_g": 18},
    },
    {
        "name": "Roast Turkey Plate",
        "description": "Sliced turkey, mashed potatoes, green beans.",
        "tags": ["gluten-free", "halal"],
        "allergens": ["dairy"],
        "nutrition": {"calories": 540, "protein_g": 36},
    },
    {
        "name": "Veggie Flatbread",
        "description": "Roasted vegetables on whole-grain flatbread.",
        "tags": ["vegetarian"],
        "allergens": ["wheat"],
        "nutrition": {"calories": 430, "protein_g": 16},
    },
    {
        "name": "Falafel Pita",
        "description": "Falafel, tahini, cucumber, tomato.",
        "tags": ["vegetarian"],
        "allergens": ["sesame", "wheat"],
        "nutrition": {"calories": 540, "protein_g": 19},
    },
    {
        "name": "Roasted Veggie & Farro Bowl",
        "description": "Roasted vegetables, farro, lemon vinaigrette.",
        "tags": ["vegan", "vegetarian"],
        "allergens": ["wheat"],
        "nutrition": {"calories": 480, "protein_g": 15},
    },
    {
        "name": "Salmon Power Bowl",
        "description": "Salmon, brown rice, edamame, sesame dressing.",
        "tags": ["gluten-free"],
        "allergens": ["fish", "sesame", "soy"],
        "nutrition": {"calories": 620, "protein_g": 36},
    },
    {
        "name": "Plant-Based Burger",
        "description": "Vegan patty with lettuce and tomato on bun.",
        "tags": ["vegan", "vegetarian"],
        "allergens": ["wheat", "soy"],
        "nutrition": {"calories": 540, "protein_g": 22},
    },
    {
        "name": "Kosher Grilled Salmon Plate",
        "description": "Grilled salmon with roasted potatoes and asparagus.",
        "tags": ["gluten-free", "kosher"],
        "allergens": ["fish"],
        "nutrition": {"calories": 560, "protein_g": 34},
    },
    {
        "name": "Nut-Free Chicken Salad Wrap",
        "description": "Diced chicken with celery and herbs in a flour tortilla.",
        "tags": ["nut-free"],
        "allergens": ["wheat", "egg"],
        "nutrition": {"calories": 510, "protein_g": 28},
    },
]

DINNER_POOL = [
    {
        "name": "Baked Salmon with Quinoa",
        "description": "Herb-baked salmon and roasted broccoli.",
        "tags": ["gluten-free"],
        "allergens": ["fish"],
        "nutrition": {"calories": 580, "protein_g": 40},
    },
    {
        "name": "Tofu Veggie Stir-Fry",
        "description": "Marinated tofu with mixed vegetables.",
        "tags": ["vegan", "vegetarian"],
        "allergens": ["soy"],
        "nutrition": {"calories": 480, "protein_g": 22},
    },
    {
        "name": "Hearty Lentil Stew",
        "description": "Tomato-based lentil stew with root vegetables.",
        "tags": ["vegan", "vegetarian", "gluten-free"],
        "allergens": [],
        "nutrition": {"calories": 420, "protein_g": 23},
    },
    {
        "name": "Chicken Coconut Curry",
        "description": "Mild coconut curry with jasmine rice.",
        "tags": ["halal", "gluten-free"],
        "allergens": ["coconut"],
        "nutrition": {"calories": 610, "protein_g": 32},
    },
    {
        "name": "Vegan Vegetable Curry",
        "description": "Chickpeas and vegetables in coconut curry.",
        "tags": ["vegan", "vegetarian", "gluten-free"],
        "allergens": ["coconut"],
        "nutrition": {"calories": 540, "protein_g": 20},
    },
    {
        "name": "Pesto Pasta with Chicken",
        "description": "Whole-wheat pasta with basil pesto and grilled chicken.",
        "tags": [],
        "allergens": ["wheat", "dairy", "tree nuts"],
        "nutrition": {"calories": 690, "protein_g": 34},
    },
    {
        "name": "Stuffed Bell Peppers",
        "description": "Peppers filled with rice, beans, and vegetables.",
        "tags": ["vegetarian", "gluten-free"],
        "allergens": [],
        "nutrition": {"calories": 510, "protein_g": 19},
    },
    {
        "name": "BBQ Pulled Jackfruit Sandwich",
        "description": "Smoky pulled jackfruit on toasted bun with slaw.",
        "tags": ["vegan", "vegetarian"],
        "allergens": ["wheat"],
        "nutrition": {"calories": 560, "protein_g": 16},
    },
    {
        "name": "Kosher Herb Roasted Chicken",
        "description": "Herb roasted chicken with roasted carrots and potatoes.",
        "tags": ["gluten-free", "kosher"],
        "allergens": [],
        "nutrition": {"calories": 590, "protein_g": 37},
    },
    {
        "name": "Dairy-Free Beef Chili",
        "description": "Slow-simmered beef chili with beans and spices.",
        "tags": ["gluten-free", "dairy-free"],
        "allergens": [],
        "nutrition": {"calories": 620, "protein_g": 35},
    },
]

# --------- HELPERS ---------
def make_items(pool, day_str, loc_id, meal_type, count=10):
    """Deterministically pick `count` items from a pool for this location+day+meal."""
    random.seed(hash((day_str, loc_id, meal_type)) & 0xFFFFFFFF)
    chosen = random.sample(pool, count)
    items = []
    for idx, base in enumerate(chosen):
        item = json.loads(json.dumps(base))  # deep copy
        slug = base["name"].lower().replace(" ", "_").replace("&", "").replace("-", "_")
        item["id"] = f"{loc_id}_{meal_type}_{slug}_{idx}"
        items.append(item)
    return items

def build_meals_for_location(day_str, loc_id, is_cafe=False):
    meals = []
    for meal_type, (start, end) in MEAL_SLOTS.items():
        if meal_type == "breakfast":
            pool = BREAKFAST_POOL
        elif meal_type == "lunch":
            pool = LUNCH_POOL
        else:
            pool = DINNER_POOL

        # 10 items for every meal at halls and cafés (your Option A)
        items = make_items(pool, day_str, loc_id, meal_type, count=10)

        meals.append(
            {
                "type": meal_type,
                "start_time": start,
                "end_time": end,
                "stations": [
                    {
                        "name": meal_type.capitalize(),
                        "items": items,
                    }
                ],
            }
        )
    return meals

# --------- BUILD DATA ---------
days = []
for offset in range(NUM_DAYS):
    day = START_DATE + dt.timedelta(days=offset)
    day_str = day.isoformat()
    cafes_block = []

    # Dining halls
    for hall_id, hall_name in DINING_HALLS:
        cafes_block.append(
            {
                "id": hall_id,
                "name": hall_name,
                "meals": build_meals_for_location(day_str, hall_id, is_cafe=False),
            }
        )

    # Cafés
    for cafe_id, cafe_name in CAFES:
        cafes_block.append(
            {
                "id": cafe_id,
                "name": cafe_name,
                "meals": build_meals_for_location(day_str, cafe_id, is_cafe=True),
            }
        )

    days.append({"date": day_str, "cafes": cafes_block})

mock_week = {
    "campus": "MIT",
    "source": "Mock Bon Appetit-style data for NutriDTILE one-week, varied menus",
    "generated_on": dt.date.today().isoformat(),
    "days": days,
}

# --------- WRITE FILE ---------
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(mock_week, f, indent=2)

print(f"Wrote {OUTPUT_FILE} with {len(days)} days, {len(DINING_HALLS)} halls, {len(CAFES)} cafés.")
