# -*- coding: utf-8 -*-
# AJOYIB PIZZA - COMPLETE DATA GENERATOR
# Generates 2015-2026 data with Uzbek holidays and seasonality
# Run: python ajoyib_generator.py

import csv
import random
import os
from datetime import datetime, timedelta
from collections import defaultdict
import time

# ============================================================================
# CONFIGURATION
# ============================================================================

OUTPUT_DIR = r"C:\Users\User\Desktop\MAAB\PBI_Data\Ajoyib_Pizza"
os.makedirs(OUTPUT_DIR, exist_ok=True)

random.seed(42)

# ============================================================================
# UZBEK HOLIDAYS & ISLAMIC DATES
# ============================================================================

FIXED_HOLIDAYS = {
    (1, 1): ("New Year", 1.25, 3),
    (3, 8): ("Womens Day", 1.15, 1),
    (3, 21): ("Navroz", 1.45, 3),
    (5, 25): ("Last Bell", 1.20, 1),
    (6, 1): ("Childrens Day", 1.30, 1),
    (9, 1): ("Independence Day", 1.30, 1),
    (10, 1): ("Teachers Day", 1.10, 1),

}

ISLAMIC_HOLIDAYS = {
    2015: [("Ramadan", datetime(2015, 6, 18), 30, None), ("Eid al-Fitr", datetime(2015, 7, 17), 3, 1.40), ("Eid al-Adha", datetime(2015, 9, 24), 4, 1.35)],
    2016: [("Ramadan", datetime(2016, 6, 6), 30, None), ("Eid al-Fitr", datetime(2016, 7, 6), 3, 1.40), ("Eid al-Adha", datetime(2016, 9, 12), 4, 1.35)],
    2017: [("Ramadan", datetime(2017, 5, 27), 30, None), ("Eid al-Fitr", datetime(2017, 6, 25), 3, 1.40), ("Eid al-Adha", datetime(2017, 9, 1), 4, 1.35)],
    2018: [("Ramadan", datetime(2018, 5, 16), 30, None), ("Eid al-Fitr", datetime(2018, 6, 15), 3, 1.40), ("Eid al-Adha", datetime(2018, 8, 22), 4, 1.35)],
    2019: [("Ramadan", datetime(2019, 5, 6), 30, None), ("Eid al-Fitr", datetime(2019, 6, 4), 3, 1.40), ("Eid al-Adha", datetime(2019, 8, 11), 4, 1.35)],
    2020: [("Ramadan", datetime(2020, 4, 24), 30, None), ("Eid al-Fitr", datetime(2020, 5, 24), 3, 1.40), ("Eid al-Adha", datetime(2020, 7, 31), 4, 1.35)],
    2021: [("Ramadan", datetime(2021, 4, 13), 30, None), ("Eid al-Fitr", datetime(2021, 5, 13), 3, 1.40), ("Eid al-Adha", datetime(2021, 7, 20), 4, 1.35)],
    2022: [("Ramadan", datetime(2022, 4, 2), 30, None), ("Eid al-Fitr", datetime(2022, 5, 2), 3, 1.40), ("Eid al-Adha", datetime(2022, 7, 9), 4, 1.35)],
    2023: [("Ramadan", datetime(2023, 3, 23), 30, None), ("Eid al-Fitr", datetime(2023, 4, 21), 3, 1.40), ("Eid al-Adha", datetime(2023, 6, 28), 4, 1.35)],
    2024: [("Ramadan", datetime(2024, 3, 11), 30, None), ("Eid al-Fitr", datetime(2024, 4, 10), 3, 1.40), ("Eid al-Adha", datetime(2024, 6, 17), 4, 1.35)],
    2025: [("Ramadan", datetime(2025, 3, 1), 30, None), ("Eid al-Fitr", datetime(2025, 3, 30), 3, 1.40), ("Eid al-Adha", datetime(2025, 6, 7), 4, 1.35)],
    2026: [("Ramadan", datetime(2026, 2, 18), 30, None), ("Eid al-Fitr", datetime(2026, 3, 20), 3, 1.40), ("Eid al-Adha", datetime(2026, 5, 27), 4, 1.35)],
}

# ============================================================================
# BRANCH TIMELINE (75 branches total)
# ============================================================================

BRANCH_TIMELINE = {
    1: ("Toshkent", "Tashkent", "2015-01-01"),
    2: ("Toshkent", "Tashkent", "2015-06-01"),
    3: ("Toshkent", "Tashkent", "2015-10-01"),
    4: ("Toshkent", "Tashkent", "2016-03-01"),
    5: ("Toshkent", "Tashkent", "2016-07-01"),
    6: ("Samarqand", "Samarkand", "2016-09-01"),
    7: ("Toshkent", "Tashkent", "2017-02-01"),
    8: ("Toshkent", "Tashkent", "2017-05-01"),
    9: ("Buxoro", "Bukhara", "2017-08-01"),
    10: ("Samarqand", "Samarkand", "2017-11-01"),
    11: ("Toshkent", "Tashkent", "2018-01-01"),
    12: ("Toshkent", "Tashkent", "2018-04-01"),
    13: ("Andijon", "Andijan", "2018-06-01"),
    14: ("Fargona", "Fergana", "2018-09-01"),
    15: ("Namangan", "Namangan", "2018-11-01"),
    16: ("Toshkent", "Tashkent", "2019-01-01"),
    17: ("Toshkent", "Tashkent", "2019-03-01"),
    18: ("Xorazm", "Urgench", "2019-05-01"),
    19: ("Qashqadaryo", "Qarshi", "2019-07-01"),
    20: ("Navoiy", "Navoi", "2019-09-01"),
    21: ("Surxondaryo", "Termez", "2019-11-01"),
    22: ("Toshkent", "Tashkent", "2020-02-01"),
    23: ("Toshkent", "Tashkent", "2020-08-01"),
    24: ("Jizzax", "Jizzakh", "2020-10-01"),
    25: ("Toshkent", "Tashkent", "2021-01-01"),
    26: ("Toshkent", "Tashkent", "2021-03-01"),
    27: ("Samarqand", "Samarkand", "2021-05-01"),
    28: ("Buxoro", "Bukhara", "2021-07-01"),
    29: ("Andijon", "Andijan", "2021-09-01"),
    30: ("Fargona", "Fergana", "2021-11-01"),
    31: ("Toshkent", "Tashkent", "2022-01-01"),
    32: ("Toshkent", "Tashkent", "2022-02-01"),
    33: ("Toshkent", "Tashkent", "2022-04-01"),
    34: ("Namangan", "Namangan", "2022-05-01"),
    35: ("Sirdaryo", "Gulistan", "2022-07-01"),
    36: ("Qashqadaryo", "Qarshi", "2022-09-01"),
    37: ("Xorazm", "Urgench", "2022-10-01"),
    38: ("Toshkent viloyati", "Chirchik", "2022-12-01"),
    39: ("Toshkent", "Tashkent", "2023-01-01"),
    40: ("Toshkent", "Tashkent", "2023-02-01"),
    41: ("Toshkent", "Tashkent", "2023-03-01"),
    42: ("Samarqand", "Samarkand", "2023-04-01"),
    43: ("Buxoro", "Bukhara", "2023-05-01"),
    44: ("Andijon", "Andijan", "2023-06-01"),
    45: ("Fargona", "Fergana", "2023-07-01"),
    46: ("Namangan", "Namangan", "2023-08-01"),
    47: ("Navoiy", "Navoi", "2023-09-01"),
    48: ("Surxondaryo", "Termez", "2023-10-01"),
    49: ("Qoraqalpogiston", "Nukus", "2023-11-01"),
    50: ("Toshkent viloyati", "Olmaliq", "2023-12-01"),
    51: ("Toshkent", "Tashkent", "2024-01-01"),
    52: ("Toshkent", "Tashkent", "2024-02-01"),
    53: ("Toshkent", "Tashkent", "2024-03-01"),
    54: ("Samarqand", "Samarkand", "2024-04-01"),
    55: ("Buxoro", "Bukhara", "2024-05-01"),
    56: ("Andijon", "Andijan", "2024-06-01"),
    57: ("Fargona", "Fergana", "2024-07-01"),
    58: ("Jizzax", "Jizzakh", "2024-08-01"),
    59: ("Qashqadaryo", "Qarshi", "2024-09-01"),
    60: ("Xorazm", "Urgench", "2024-10-01"),
    61: ("Toshkent viloyati", "Angren", "2024-11-01"),
    62: ("Toshkent viloyati", "Bekobod", "2024-12-01"),
    63: ("Toshkent", "Tashkent", "2025-01-01"),
    64: ("Toshkent", "Tashkent", "2025-02-01"),
    65: ("Toshkent", "Tashkent", "2025-03-01"),
    66: ("Samarqand", "Samarkand", "2025-04-01"),
    67: ("Buxoro", "Bukhara", "2025-05-01"),
    68: ("Namangan", "Namangan", "2025-06-01"),
    69: ("Andijon", "Andijan", "2025-07-01"),
    70: ("Fargona", "Fergana", "2025-08-01"),
    71: ("Navoiy", "Navoi", "2025-09-01"),
    72: ("Qoraqalpogiston", "Nukus", "2025-10-01"),
    73: ("Almaty", "Almaty", "2026-01-15"),
    74: ("Astana", "Astana", "2026-03-01"),
    75: ("Shymkent", "Shymkent", "2026-05-01"),
}

REGIONS_MAP = {
    "Toshkent": 1, "Toshkent viloyati": 2, "Samarqand": 3, "Buxoro": 4, "Andijon": 5,
    "Fargona": 6, "Namangan": 7, "Xorazm": 8, "Qashqadaryo": 9, "Surxondaryo": 10,
    "Navoiy": 11, "Jizzax": 12, "Sirdaryo": 13, "Qoraqalpogiston": 14,
    "Almaty": 15, "Astana": 16, "Shymkent": 17,
}

# ============================================================================
# PRODUCTS & MENU
# ============================================================================

PRODUCTS = [
    # --- PIZZAS (Category 1) ---
    (101, 1, "PZ_AJOY", "Ajoyib Pizza", "Ажойиб", 85000, True),
    (102, 1, "PZ_ALFR", "Mazza", "Мазза", 78000, True),
    (103, 1, "PZ_PEPP", "Pepperoni", "Пепперони", 72000, True),
    (104, 1, "PZ_DBLP", "Double Pepperoni", "Двойная Пепперони", 88000, True),
    (105, 1, "PZ_MARG", "Margherita", "Маргарита", 60000, True),
    (106, 1, "PZ_4SEAS", "Four Seasons", "Четыре сезона", 95000, True),
    (107, 1, "PZ_MEAT", "Meat Mix", "Мясной микс", 98000, True),
    (108, 1, "PZ_DBLCH", "Double Cheeseburger", "Дабл чизбургер", 85000, True),
    (109, 1, "PZ_BBQ", "BBQ Chicken", "Курица барбекю", 78000, True),
    (110, 1, "PZ_CHMUSH", "Chicken Mushroom", "Курица с грибами", 75000, False),
    (111, 1, "PZ_CHCHS", "Cheesy Chicken", "Сырный цыплёнок", 78000, True),
    (112, 1, "PZ_RANCH", "Chicken Ranch", "Цыплёнок ранч", 78000, False),
    (113, 1, "PZ_DONAR", "Chicken Doner", "Куриный донар", 75000, True),
    (114, 1, "PZ_TEXAS", "Texas Grill", "Техасский гриль", 82000, False),
    (115, 1, "PZ_DONPIZ", "Doner Pizza", "Донар пицца", 78000, True),
    (116, 1, "PZ_CHEDD", "Cheddar Doner", "Чеддер донар", 80000, False),
    (117, 1, "PZ_KEBAB", "Kebab", "Кебаб", 82000, True),
    (118, 1, "PZ_MEX", "Mexican", "Мексиканская 🌶", 85000, False),
    (119, 1, "PZ_JALA", "Jalapeno", "Халапеньо 🌶", 85000, False),
    (120, 1, "PZ_4CHS", "Four Cheese", "4 сыра", 90000, True),
    (121, 1, "PZ_CHS", "Cheese Pizza", "Сырная пицца", 65000, False),
    (122, 1, "PZ_VEGA", "Vegaboom", "Вегабум", 60000, False),
    (123, 1, "PZ_KIDS1", "Mr Polvon", "Болажон", 45000, False),

    # --- SNACKS (Category 3) ---
    (301, 3, "SN_BELGR", "Bellisster Grill", "Беллисстер гриль", 32000, True),
    (302, 3, "SN_BELCH", "Chicken Bellisster", "Куриный беллисстер", 28000, True),
    (303, 3, "SN_BELMT", "Meat Bellisster", "Мясной беллисстер", 30000, False),
    (304, 3, "SN_BELCH", "Chef Bellisster", "Беллисстер от шефа", 32000, False),
    (305, 3, "SN_PROLL", "Pepperoni Rolls 12pc",
     "Пепперони-роллы (12 шт)", 35000, True),
    (306, 3, "SN_CHIAB", "Meat Ciabatta", "Мясная Чиабатта", 32000, False),
    (307, 3, "SN_CHIAP", "Spicy Ciabatta", "Пикантная Чиабатта", 32000, False),
    (308, 3, "SN_CHIAC", "Cheese Ciabatta", "Сырная Чиабатта", 28000, False),
    (309, 3, "SN_WING5", "Chicken Wings 5pc",
     "Куриные крылышки (5 шт)", 35000, True),
    (310, 3, "SN_STR5", "Chicken Strips 5pc",
     "Куриные стрипсы (5 шт)", 32000, True),
    (311, 3, "SN_BITBB", "BBQ Bites", "Байтсы барбекю", 25000, False),
    (312, 3, "SN_BITCH", "Cheesy Bites", "Байтсы сырные", 25000, False),
    (313, 3, "SN_FRIES", "French Fries", "Картошка фри", 18000, True),
    (314, 3, "SN_WEDG", "Potato Wedges", "Картошка по-деревенски", 20000, True),
    (315, 3, "SN_PASTA", "Pasta Alfredo", "Паста альфредо", 38000, False),

    # --- DRINKS (Category 2) ---
    (201, 2, "DR_COLA5", "Coca-Cola 0.5L", "Coca-Cola 0.5л", 9000, True),
    (202, 2, "DR_COLA1", "Coca-Cola 1.0L", "Coca-Cola 1л", 15000, True),
    (203, 2, "DR_COLA15", "Coca-Cola 1.5L", "Coca-Cola 1.5л", 19000, True),
    (204, 2, "DR_FANTA5", "Fanta 0.5L", "Fanta 0.5л", 9000, False),
    (205, 2, "DR_SPRIT5", "Sprite 0.5L", "Sprite 0.5л", 9000, False),
    (206, 2, "DR_FUSE", "Fuse Tea", "Fuse Tea", 10000, False),
    (207, 2, "DR_JUICE", "Juice 1L", "Сок 1л (Piko)", 22000, False),
    (208, 2, "DR_MOJITO", "Mojito Lemonade", "Лимонад Мохито", 18000, True),
    (209, 2, "DR_WATER", "Water 0.5L", "Вода 0.5л", 5000, True),
    (210, 2, "DR_TEA_G", "Green Tea", "Чай Зеленый", 8000, True),
    (211, 2, "DR_TEA_B", "Black Tea", "Чай Черный", 8000, True),
    (212, 2, "DR_COFF_A", "Americano", "Американо", 15000, False),
    (213, 2, "DR_COFF_L", "Latte", "Латте", 18000, True),
    (214, 2, "DR_COFF_C", "Cappuccino", "Капучино", 18000, True),

    # --- DESSERTS (Category 4) ---
    (401, 4, "DS_CINN4", "Cinnamons 4pc", "Синнамончики (4 шт)", 15000, True),
    (402, 4, "DS_CINN8", "Cinnamons 8pc", "Синнамончики (8 шт)", 25000, True),
    (403, 4, "DS_DONUT", "Donut", "Донат (Пончик)", 18000, False),
    (404, 4, "DS_CHEEK", "Cheesecake", "Чизкейк", 30000, True),
    (405, 4, "DS_FOND", "Chocolate Fondant", "Шоколадный фондан", 28000, False),

    # --- SALADS (Category 5) ---
    (501, 5, "SL_GREEK", "Greek Salad", "Салат Греческий", 32000, False),
    (502, 5, "SL_CAES", "Caesar Salad", "Салат Цезарь", 35000, True),

    # --- COMBOS (Category 6) ---
    (601, 6, "CB_DON2", "Doner Double", "Донарная двойка", 140000, True),
    (602, 6, "CB_2PLUS1", "2+1 Pizza", "Комбо 2+1", 180000, True),
    (603, 6, "CB_FEAST", "Big Feast", "Большой пир", 350000, True),
    (604, 6, "CB_BARAKA", "Baraka Combo", "Барака комбо", 120000, True),
    (605, 6, "CB_PUBG", "PUBG Combo", "PUBG комбо", 65000, True),
]

BASKET_PATTERNS = [
    ("pizza_drink", [(1, 1), (2, 1)], 0.35),
    ("pizza_drink_side", [(1, 1), (2, 1), (3, 1)], 0.25),
    ("family_meal", [(1, 2), (2, 3), (3, 1), (4, 1)], 0.10),
    ("pizza_salad", [(1, 1), (5, 1), (2, 1)], 0.08),
    ("quick_lunch", [(1, 1)], 0.12),
    ("dessert_combo", [(4, 2), (2, 1)], 0.05),
    ("full_dinner", [(5, 1), (1, 1), (2, 2), (4, 1)], 0.05),
]

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================


def is_ramadan(date):
    year = date.year
    if year in ISLAMIC_HOLIDAYS:
        for item in ISLAMIC_HOLIDAYS[year]:
            if item[0] == "Ramadan":
                return item[1] <= date < item[1] + timedelta(days=item[2])
    return False


def get_date_multiplier(date):
    mult = 1.0
    year = date.year
    month = date.month
    weekday = date.weekday()

    for (h_month, h_day), (name, h_mult, duration) in FIXED_HOLIDAYS.items():
        holiday_start = datetime(year, h_month, h_day)
        if holiday_start <= date < holiday_start + timedelta(days=duration):
            mult *= h_mult
            break

    if year in ISLAMIC_HOLIDAYS:
        for holiday in ISLAMIC_HOLIDAYS[year]:
            if len(holiday) == 4 and holiday[3] is not None:
                name, start, duration, h_mult = holiday
                if start <= date < start + timedelta(days=duration):
                    mult *= h_mult
                    break

    if month in [6, 7, 8]:
        mult *= 1.15
    elif month == 1:
        mult *= 1.15
    elif month in [11, 12]:
        mult *= 1.05
    elif month in [2, 3]:
        mult *= 0.95

    if weekday in [4, 5]:
        mult *= 1.25
    elif weekday == 6:
        mult *= 1.15
    elif weekday == 0:
        mult *= 0.85

    return mult


def get_channel_distribution(date, is_ram):
    year = date.year

    if year <= 2015:
        types = {"dine_in": 0.75, "delivery": 0.15, "pickup": 0.10}
        sources = {"pos": 1.0}
    elif year <= 2017:
        types = {"dine_in": 0.65, "delivery": 0.25, "pickup": 0.10}
        sources = {"pos": 0.95, "callcenter": 0.05}
    elif year <= 2019:
        if date >= datetime(2018, 6, 1):
            types = {"dine_in": 0.55, "delivery": 0.35, "pickup": 0.10}
            sources = {"pos": 0.75, "callcenter": 0.10,
                       "app": 0.10, "web": 0.05}
        else:
            types = {"dine_in": 0.60, "delivery": 0.30, "pickup": 0.10}
            sources = {"pos": 0.85, "callcenter": 0.15}
    elif year == 2020:
        if date >= datetime(2020, 3, 15):
            types = {"dine_in": 0.20, "delivery": 0.70, "pickup": 0.10}
            sources = {"pos": 0.30, "callcenter": 0.15,
                       "app": 0.35, "web": 0.15, "aggregator": 0.05}
        else:
            types = {"dine_in": 0.50, "delivery": 0.40, "pickup": 0.10}
            sources = {"pos": 0.60, "callcenter": 0.10,
                       "app": 0.20, "web": 0.10}
    elif year == 2021:
        types = {"dine_in": 0.40, "delivery": 0.50, "pickup": 0.10}
        sources = {"pos": 0.45, "callcenter": 0.10,
                   "app": 0.30, "web": 0.10, "aggregator": 0.05}
    elif year == 2022:
        types = {"dine_in": 0.45, "delivery": 0.45, "pickup": 0.10}
        sources = {"pos": 0.40, "callcenter": 0.08,
                   "app": 0.32, "web": 0.12, "aggregator": 0.08}
    else:
        types = {"dine_in": 0.40, "delivery": 0.48,
                 "pickup": 0.07, "drive_thru": 0.05}
        sources = {"pos": 0.30, "kiosk": 0.10, "app": 0.35,
                   "web": 0.10, "aggregator": 0.10, "callcenter": 0.05}

    if is_ram:
        dine_in_reduction = types.get("dine_in", 0) * 0.40
        types["dine_in"] = types.get("dine_in", 0) - dine_in_reduction
        types["delivery"] = types.get("delivery", 0) + dine_in_reduction * 0.80
        types["pickup"] = types.get("pickup", 0) + dine_in_reduction * 0.20
        if "app" in sources:
            sources["app"] *= 1.20
            sources["pos"] *= 0.70
            total = sum(sources.values())
            sources = {k: v/total for k, v in sources.items()}

    return types, sources


def get_active_branches(date):
    date_str = date.strftime("%Y-%m-%d")
    return [bid for bid, (_, _, open_date) in BRANCH_TIMELINE.items() if date_str >= open_date]


def generate_order_items(order_id):
    r = random.random()
    cumulative = 0
    selected_pattern = BASKET_PATTERNS[0]

    for name, categories, prob in BASKET_PATTERNS:
        cumulative += prob
        if r <= cumulative:
            selected_pattern = (name, categories, prob)
            break

    _, cat_quantities, _ = selected_pattern
    items = []
    total = 0

    for cat_id, qty in cat_quantities:
        cat_products = [p for p in PRODUCTS if p[1] == cat_id]
        if not cat_products:
            continue
        weights = [5 if p[6] else 1 for p in cat_products]

        for _ in range(qty):
            product = random.choices(cat_products, weights=weights)[0]
            if cat_id == 1:
                # Обновленные размеры: 25cm, 30cm, 35cm
                size_mult = random.choices(
                    [0.75, 1.0, 1.35], weights=[0.2, 0.5, 0.3])[0]
                size_name = {0.75: "Small 25cm",
                             1.0: "Medium 30cm", 1.35: "Large 35cm"}[size_mult]
            else:
                size_mult = 1.0
                size_name = "Standard"

            price = int(product[5] * size_mult)
            items.append({
                "order_id": order_id,
                "product_id": product[0],
                "product_code": product[2],
                "product_name": product[3],
                "variant_name": size_name,
                "quantity": 1,
                "unit_price": price,
                "discount_amount": 0,
                "total_price": price,
            })
            total += price

    return items, total


def get_payment_method(year):
    if year <= 2017:
        return random.choices(["cash", "card"], weights=[0.85, 0.15])[0]
    elif year <= 2020:
        return random.choices(["cash", "card", "click", "payme"], weights=[0.50, 0.25, 0.15, 0.10])[0]
    else:
        return random.choices(["cash", "card", "click", "payme", "uzcard"], weights=[0.25, 0.20, 0.25, 0.20, 0.10])[0]

# ============================================================================
# MODULE GENERATORS
# ============================================================================


def generate_module_01_core():
    print("\n[1/11] Generating Core Reference Data...")

    brands = [{"id": 1, "code": "AJOYIB", "name": "Ajoyib Pizza",
               "name_local": "Ajoyib Pitsa", "founded_year": 2015}]

    regions = [
        {"id": 1, "country_code": "UZB", "name": "Toshkent",
            "name_en": "Tashkent City", "currency": "UZS"},
        {"id": 2, "country_code": "UZB", "name": "Toshkent viloyati",
            "name_en": "Tashkent Region", "currency": "UZS"},
        {"id": 3, "country_code": "UZB", "name": "Samarqand",
            "name_en": "Samarkand", "currency": "UZS"},
        {"id": 4, "country_code": "UZB", "name": "Buxoro",
            "name_en": "Bukhara", "currency": "UZS"},
        {"id": 5, "country_code": "UZB", "name": "Andijon",
            "name_en": "Andijan", "currency": "UZS"},
        {"id": 6, "country_code": "UZB", "name": "Fargona",
            "name_en": "Fergana", "currency": "UZS"},
        {"id": 7, "country_code": "UZB", "name": "Namangan",
            "name_en": "Namangan", "currency": "UZS"},
        {"id": 8, "country_code": "UZB", "name": "Xorazm",
            "name_en": "Khorezm", "currency": "UZS"},
        {"id": 9, "country_code": "UZB", "name": "Qashqadaryo",
            "name_en": "Kashkadarya", "currency": "UZS"},
        {"id": 10, "country_code": "UZB", "name": "Surxondaryo",
            "name_en": "Surkhandarya", "currency": "UZS"},
        {"id": 11, "country_code": "UZB", "name": "Navoiy",
            "name_en": "Navoi", "currency": "UZS"},
        {"id": 12, "country_code": "UZB", "name": "Jizzax",
            "name_en": "Jizzakh", "currency": "UZS"},
        {"id": 13, "country_code": "UZB", "name": "Sirdaryo",
            "name_en": "Syrdarya", "currency": "UZS"},
        {"id": 14, "country_code": "UZB", "name": "Qoraqalpogiston",
            "name_en": "Karakalpakstan", "currency": "UZS"},
        {"id": 15, "country_code": "KAZ", "name": "Almaty",
            "name_en": "Almaty", "currency": "KZT"},
        {"id": 16, "country_code": "KAZ", "name": "Astana",
            "name_en": "Astana", "currency": "KZT"},
        {"id": 17, "country_code": "KAZ", "name": "Shymkent",
            "name_en": "Shymkent", "currency": "KZT"},
    ]

    streets = ["Amir Temur", "Navoiy", "Mustaqillik", "Bobur",
               "Shota Rustaveli", "Buyuk Turon", "Mirzo Ulugbek", "Beruniy"]
    branches = []
    for bid, (region, city, open_date) in BRANCH_TIMELINE.items():
        region_id = REGIONS_MAP.get(region, 1)
        street = random.choice(streets)
        street_num = random.randint(1, 100)
        capacity = random.randint(60, 120) if city in [
            "Tashkent", "Almaty", "Astana"] else random.randint(40, 80)

        branches.append({
            "id": bid,
            "brand_id": 1,
            "region_id": region_id,
            "code": "BR" + str(bid).zfill(3),
            "name": "Ajoyib Pizza " + city + " #" + str(bid),
            "name_local": "Ajoyib Pitsa " + city + " #" + str(bid),
            "address": str(street_num) + " " + street + " kochasi",
            "city": city,
            "latitude": round(41.3 + random.uniform(-2, 2), 6),
            "longitude": round(69.3 + random.uniform(-4, 4), 6),
            "phone": "+998" + str(random.randint(90, 99)) + str(random.randint(1000000, 9999999)),
            "capacity_seats": capacity,
            "has_dine_in": True,
            "has_delivery": True,
            "has_pickup": True,
            "has_drive_thru": bid > 45,
            "opened_at": open_date,
            "is_active": True,
        })

    roles = [
        {"id": 1, "code": "ADMIN", "name": "Administrator"},
        {"id": 2, "code": "MANAGER", "name": "Branch Manager"},
        {"id": 3, "code": "CASHIER", "name": "Cashier"},
        {"id": 4, "code": "SERVER", "name": "Server/Waiter"},
        {"id": 5, "code": "COOK", "name": "Kitchen Staff"},
        {"id": 6, "code": "COURIER", "name": "Delivery Courier"},
        {"id": 7, "code": "ANALYST", "name": "Business Analyst"},
        {"id": 8, "code": "VIEWER", "name": "Read-only Viewer"},
    ]

    tables = {
        "01_brands": brands,
        "01_regions": regions,
        "01_branches": branches,
        "01_roles": roles
    }

    for table_name, data in tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(
        f"  ✓ Done: brands={len(brands)}, regions={len(regions)}, branches={len(branches)}, roles={len(roles)}")
    return branches


def generate_module_02_menu():
    print("\n[2/11] Generating Menu & Products...")

    categories = [
        {"id": 1, "code": "PIZZA", "name": "Pizza", "name_ru": "Пицца"},
        {"id": 2, "code": "DRINKS", "name": "Drinks", "name_ru": "Напитки"},
        {"id": 3, "code": "SNACKS", "name": "Snacks", "name_ru": "Закуски"},
        {"id": 4, "code": "DESSERT", "name": "Desserts", "name_ru": "Десерты"},
        {"id": 5, "code": "SALADS", "name": "Salads", "name_ru": "Салаты"},
        {"id": 6, "code": "COMBOS", "name": "Combos", "name_ru": "Комбо"},
        {"id": 7, "code": "SAUCES", "name": "Sauces", "name_ru": "Соусы"},
    ]

    products = []
    for p in PRODUCTS:
        products.append({
            "id": p[0],
            "category_id": p[1],
            "code": p[2],
            "name": p[3],
            "name_ru": p[4],
            "base_price": p[5],
            "is_popular": p[6]
        })

    variants = []
    vid = 0
    for p in products:
        # Для пицц: размеры 25, 30, 35 и опции теста
        if p["category_id"] == 1:
            # Стандартные размеры
            sizes = [
                ("Small 25cm", 0.75),
                ("Medium 30cm", 1.0),
                ("Large 35cm", 1.35)
            ]

            for size_name, mult in sizes:
                vid += 1
                variants.append({
                    "id": vid,
                    "product_id": p["id"],
                    "name": f"{size_name} - Traditional Dough",
                    "price_multiplier": mult
                })

                # Добавляем вариант с тонким тестом (такая же цена)
                vid += 1
                variants.append({
                    "id": vid,
                    "product_id": p["id"],
                    "name": f"{size_name} - Thin Dough",
                    "price_multiplier": mult
                })

                # Опция Сырный борт (Cheese Crust) - дороже
                if "Medium" in size_name or "Large" in size_name:
                    vid += 1
                    variants.append({
                        "id": vid,
                        "product_id": p["id"],
                        "name": f"{size_name} + Cheese Crust",
                        "price_multiplier": mult + 0.2
                    })

        # Для напитков (если есть объем в названии, считаем это единственным вариантом)
        else:
            vid += 1
            variants.append(
                {"id": vid, "product_id": p["id"], "name": "Standard", "price_multiplier": 1.0})

    menu_tables = {
        "02_product_categories": categories,
        "02_products": products,
        "02_product_variants": variants
    }

    for table_name, data in menu_tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(
        f"  Done: categories={len(categories)}, products={len(products)}, variants={len(variants)}")


def generate_module_03_05_transactions():
    print("\n[3-5/11] Generating Transactional Data (2015-2026)...")
    print("  This is the largest dataset - please wait...")

    all_orders = []
    all_items = []
    all_payments = []

    order_id = 0
    item_id = 0
    payment_id = 0

    year_stats = defaultdict(
        lambda: {"orders": 0, "revenue": 0, "delivery": 0, "online": 0})
    hour_weights = [0.1]*10 + [0.3, 0.8, 1.5, 1.8, 1.2,
                               0.8, 0.9, 1.2, 1.8, 2.0, 1.8, 1.5, 1.0, 0.5]

    for year in range(2015, 2027):
        year_start = time.time()

        if year <= 2016:
            base_orders = 15
        elif year <= 2018:
            base_orders = 22
        elif year <= 2020:
            base_orders = 28
        elif year <= 2022:
            base_orders = 35
        else:
            base_orders = 42

        start_date = datetime(year, 1, 1)
        end_date = datetime(year, 12, 31)
        current = start_date

        while current <= end_date:
            active_branches = get_active_branches(current)
            if not active_branches:
                current += timedelta(days=1)
                continue

            multiplier = get_date_multiplier(current)
            is_ram = is_ramadan(current)
            order_types, order_sources = get_channel_distribution(
                current, is_ram)

            for branch_id in active_branches:
                num_orders = int(base_orders * multiplier *
                                 random.uniform(0.7, 1.3))

                for _ in range(num_orders):
                    order_id += 1

                    order_type = random.choices(
                        list(order_types.keys()), weights=list(order_types.values()))[0]
                    order_source = random.choices(
                        list(order_sources.keys()), weights=list(order_sources.values()))[0]

                    hour = random.choices(range(24), weights=hour_weights)[0]
                    order_time = current.replace(hour=hour, minute=random.randint(
                        0, 59), second=random.randint(0, 59))

                    items, subtotal = generate_order_items(order_id)
                    for item in items:
                        item_id += 1
                        item["id"] = item_id

                    discount = int(
                        subtotal * random.choice([0.10, 0.15, 0.20])) if random.random() < 0.10 else 0
                    delivery_fee = random.choice(
                        [8000, 10000, 12000, 15000]) if order_type == "delivery" else 0
                    total = subtotal - discount + delivery_fee

                    payment_method = get_payment_method(year)
                    customer_id = random.randint(
                        1, 50000 + (year - 2015) * 30000) if random.random() < 0.70 else ""
                    status = random.choices(["completed", "cancelled", "refunded"], weights=[
                                            0.95, 0.03, 0.02])[0]

                    prep_times = {"dine_in": (20, 45), "delivery": (
                        30, 60), "pickup": (15, 30), "drive_thru": (10, 20)}
                    prep_min, prep_max = prep_times.get(order_type, (20, 40))
                    completed_at = order_time + \
                        timedelta(minutes=random.randint(
                            prep_min, prep_max)) if status == "completed" else None

                    order = {
                        "id": order_id,
                        "branch_id": branch_id,
                        "customer_id": customer_id,
                        "order_number": "AJO-" + str(year) + "-" + str(order_id).zfill(8),
                        "order_type": order_type,
                        "order_source": order_source,
                        "subtotal_amount": subtotal,
                        "discount_amount": discount,
                        "delivery_fee": delivery_fee,
                        "total_amount": total,
                        "payment_method": payment_method,
                        "status": status,
                        "items_count": len(items),
                        "is_ramadan": is_ram,
                        "opened_at": order_time.strftime("%Y-%m-%d %H:%M:%S"),
                        "completed_at": completed_at.strftime("%Y-%m-%d %H:%M:%S") if completed_at else "",
                    }
                    all_orders.append(order)
                    all_items.extend(items)

                    payment_id += 1
                    all_payments.append({
                        "id": payment_id,
                        "order_id": order_id,
                        "payment_method": payment_method,
                        "amount": total if status == "completed" else 0,
                        "status": "completed" if status == "completed" else "failed",
                        "paid_at": completed_at.strftime("%Y-%m-%d %H:%M:%S") if completed_at else "",
                    })

                    if status == "completed":
                        year_stats[year]["orders"] += 1
                        year_stats[year]["revenue"] += total
                        if order_type == "delivery":
                            year_stats[year]["delivery"] += 1
                        if order_source in ["app", "web", "aggregator"]:
                            year_stats[year]["online"] += 1

            current += timedelta(days=1)

        elapsed = time.time() - year_start
        s = year_stats[year]
        branches = len(get_active_branches(datetime(year, 12, 31)))
        print("    " + str(year) + ": " + str(s["orders"]).rjust(10) + " orders | " + str(round(s["revenue"]/1e9, 2)).rjust(
            6) + "B UZS | " + str(branches).rjust(2) + " branches | " + str(round(elapsed, 1)) + "s")

    print("\n  Writing orders CSV...")
    with open(OUTPUT_DIR + "/03_orders.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# MODULE 3: ORDERS\n")
        f.write("# Total: " + str(len(all_orders)) + " records\n\n")
        writer = csv.DictWriter(f, fieldnames=list(all_orders[0].keys()))
        writer.writeheader()
        writer.writerows(all_orders)

    print("  Writing order items CSV...")
    with open(OUTPUT_DIR + "/04_order_items.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# MODULE 4: ORDER ITEMS\n")
        f.write("# Total: " + str(len(all_items)) + " records\n\n")
        writer = csv.DictWriter(f, fieldnames=list(all_items[0].keys()))
        writer.writeheader()
        writer.writerows(all_items)

    print("  Writing payments CSV...")
    with open(OUTPUT_DIR + "/05_payments.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# MODULE 5: PAYMENTS\n")
        f.write("# Total: " + str(len(all_payments)) + " records\n\n")
        writer = csv.DictWriter(f, fieldnames=list(all_payments[0].keys()))
        writer.writeheader()
        writer.writerows(all_payments)

    print("\n  Done: orders=" + str(len(all_orders)) + ", items=" +
          str(len(all_items)) + ", payments=" + str(len(all_payments)))
    return all_orders


def generate_module_06_customers(all_orders):
    print("\n[6/11] Generating Customers...")

    # 1. Считаем количество заказов для каждого клиента для сегментации
    customer_counts = defaultdict(int)
    max_cid = 0

    for o in all_orders:
        cid = o.get("customer_id")
        if cid and isinstance(cid, int):
            customer_counts[cid] += 1
            if cid > max_cid:
                max_cid = cid

    # Данные для генерации имен
    uzbek_first_m = ["Aziz", "Bobur", "Dilshod", "Eldor", "Farhod", "Jasur", "Kamol", "Laziz", "Mirzo", "Nodir", "Otabek",
                     "Rustam", "Sardor", "Temur", "Ulugbek", "Vohid", "Yusuf", "Zafar", "Bekzod", "Davron", "Sanjar", "Sherzod"]
    uzbek_first_f = ["Aziza", "Dilnoza", "Feruza", "Gulnora", "Hilola", "Iroda", "Kamola", "Lola", "Madina", "Nigora",
                     "Ozoda", "Rano", "Sabina", "Umida", "Yulduz", "Zarina", "Dilfuza", "Mohira", "Nilufar", "Shahlo", "Sevara", "Malika"]
    uzbek_last = ["Alimov", "Boboev", "Djuraev", "Ergashev", "Fayzullayev", "Hamidov", "Ibragimov", "Jurayev", "Karimov", "Latipov", "Mamatov",
                  "Nazarov", "Ochillov", "Pardayev", "Rahimov", "Saidov", "Toshmatov", "Usmonov", "Yusupov", "Zokirov", "Abdullayev", "Holmatov"]

    customers = []
    # Генерируем данные для всех ID, которые встречались в заказах (и немного сверху)
    total_customers_to_gen = max(max_cid, 20000)

    for cid in range(1, total_customers_to_gen + 1):
        is_male = random.random() < 0.55
        fn = random.choice(uzbek_first_m if is_male else uzbek_first_f)
        ln = random.choice(uzbek_last)

        # Склонение фамилий
        if not is_male:
            if ln.endswith("ov"):
                ln = ln[:-2] + "ova"
            elif ln.endswith("ev"):
                ln = ln[:-2] + "eva"
            else:
                ln = ln + "a"

        # Дата регистрации (зависит от ID, чем меньше ID, тем раньше регистрация)
        # Примерная логика: ID 1 = 2015 год, ID max = 2026 год
        estimated_year = 2015 + int((cid / total_customers_to_gen) * 11)
        estimated_year = min(estimated_year, 2026)
        reg_date = datetime(estimated_year, random.randint(
            1, 12), random.randint(1, 28))

        # Дата рождения
        birth_year = random.randint(1975, 2005)
        birth_month = random.randint(1, 12)
        birth_day = random.randint(1, 28)
        birth_date_str = f"{birth_year}-{str(birth_month).zfill(2)}-{str(birth_day).zfill(2)}"

        # Определение сегмента
        orders_count = customer_counts.get(cid, 0)
        segment = "New"  # 0-1 заказ (по умолчанию)

        if orders_count == 1:
            segment = "New"
        elif 2 <= orders_count <= 3:
            segment = "Rare"  # Разовые
        elif 4 <= orders_count <= 10:
            segment = "Regular"  # Регулярные
        elif orders_count >= 11:
            segment = "Loyal"  # Лояльные

        # Если заказов 0, но клиент сгенерирован (потенциальный лид), ставим New
        if orders_count == 0:
            segment = "New"

        customers.append({
            "id": cid,
            "first_name": fn,
            "last_name": ln,
            "phone": "+998" + str(random.randint(90, 99)) + str(random.randint(1000000, 9999999)),
            "email": fn.lower() + "." + ln.lower() + str(cid % 100) + "@mail.uz" if random.random() < 0.25 else "",
            "gender": "M" if is_male else "F",
            "birth_date": birth_date_str,
            "registration_date": reg_date.strftime("%Y-%m-%d"),
            "preferred_language": random.choice(["ru", "uz"]),
            "total_orders": orders_count,
            "segment": segment
        })

    print("  Writing customers CSV...")
    with open(OUTPUT_DIR + "/06_customers.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# MODULE 6: CUSTOMERS\n")
        f.write(f"# Total: {len(customers)} records\n\n")
        writer = csv.DictWriter(f, fieldnames=list(customers[0].keys()))
        writer.writeheader()
        writer.writerows(customers)

    print(f"  Done: {len(customers)} customers generated.")


# В конце файла нужно добавить запуск функций, если их нет:
if __name__ == "__main__":
    print("STARTING AJOYIB PIZZA DATA GENERATION...")
    branches = generate_module_01_core()
    generate_module_02_menu()
    # Эта функция должна вернуть orders
    orders = generate_module_03_05_transactions()
    generate_module_06_customers(orders)
    print("\nGENERATION COMPLETE. Files saved to " + OUTPUT_DIR)


def generate_module_07_hr(branches):
    print("\n[7/11] Generating HR & Employees...")

    positions = [
        {"id": 1, "code": "GM", "name": "General Manager",
            "department": "admin", "base_salary": 15000000},
        {"id": 2, "code": "BM", "name": "Branch Manager",
            "department": "operations", "base_salary": 8000000},
        {"id": 3, "code": "AM", "name": "Assistant Manager",
            "department": "operations", "base_salary": 5000000},
        {"id": 4, "code": "CASH", "name": "Cashier",
            "department": "service", "base_salary": 3000000},
        {"id": 5, "code": "SRV", "name": "Server",
            "department": "service", "base_salary": 2500000},
        {"id": 6, "code": "HOST", "name": "Host/Hostess",
            "department": "service", "base_salary": 2200000},
        {"id": 7, "code": "CHEF", "name": "Head Chef",
            "department": "kitchen", "base_salary": 6000000},
        {"id": 8, "code": "PIZZA", "name": "Pizzaiolo",
            "department": "kitchen", "base_salary": 4000000},
        {"id": 9, "code": "COOK", "name": "Line Cook",
            "department": "kitchen", "base_salary": 3000000},
        {"id": 10, "code": "PREP", "name": "Prep Cook",
            "department": "kitchen", "base_salary": 2500000},
        {"id": 11, "code": "DISH", "name": "Dishwasher",
            "department": "kitchen", "base_salary": 2000000},
        {"id": 12, "code": "COUR", "name": "Courier",
            "department": "delivery", "base_salary": 2800000},
        {"id": 13, "code": "DISP", "name": "Dispatcher",
            "department": "delivery", "base_salary": 3200000},
        {"id": 14, "code": "CLEAN", "name": "Cleaner",
            "department": "operations", "base_salary": 2000000},
        {"id": 15, "code": "SEC", "name": "Security",
            "department": "operations", "base_salary": 2500000},
    ]

    uzbek_first_m = ["Aziz", "Bobur", "Dilshod", "Eldor", "Farhod", "Jasur", "Kamol",
                     "Laziz", "Mirzo", "Nodir", "Otabek", "Rustam", "Sardor", "Temur", "Ulugbek"]
    uzbek_first_f = ["Aziza", "Dilnoza", "Feruza", "Gulnora", "Hilola", "Iroda",
                     "Kamola", "Lola", "Madina", "Nigora", "Ozoda", "Rano", "Sabina", "Umida", "Yulduz"]
    uzbek_last = ["Alimov", "Boboev", "Djuraev", "Ergashev", "Fayzullayev", "Hamidov", "Ibragimov",
                  "Jurayev", "Karimov", "Latipov", "Mamatov", "Nazarov", "Ochillov", "Pardayev", "Rahimov"]

    employees = []
    emp_id = 0
    for b in branches:
        open_date = datetime.strptime(b["opened_at"], "%Y-%m-%d")
        num_emp = random.randint(12, 20)
        for _ in range(num_emp):
            emp_id += 1
            pos = random.choice(positions)
            is_male = random.random() < 0.65
            fn = random.choice(uzbek_first_m if is_male else uzbek_first_f)
            ln = random.choice(uzbek_last)
            if not is_male:
                if ln.endswith("ov"):
                    ln = ln[:-2] + "ova"
                else:
                    ln = ln + "a"
            hire = open_date + timedelta(days=random.randint(0, 180))
            if hire > datetime(2026, 12, 31):
                hire = open_date
            employees.append({
                "id": emp_id,
                "branch_id": b["id"],
                "position_id": pos["id"],
                "first_name": fn,
                "last_name": ln,
                "phone": "+998" + str(random.randint(90, 99)) + str(random.randint(1000000, 9999999)),
                "hire_date": hire.strftime("%Y-%m-%d"),
                "employment_type": random.choices(["full_time", "part_time"], weights=[0.75, 0.25])[0],
                "salary": int(pos["base_salary"] * random.uniform(0.9, 1.2)),
                "is_active": random.random() < 0.90,
            })

    hr_tables = {
        "07_positions": positions,
        "07_employees": employees
    }

    for table_name, data in hr_tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(f"  ✓ Done: positions={len(positions)}, employees={len(employees)}")

    return employees


def generate_module_08_inventory():
    print("\n[8/11] Generating Inventory & Ingredients...")

    ingredients = [
        {"id": 1, "code": "FLOUR", "name": "Wheat Flour",
            "category": "dry_goods", "uom": "kg", "cost_per_unit": 8000},
        {"id": 2, "code": "YEAST", "name": "Dry Yeast",
            "category": "dry_goods", "uom": "kg", "cost_per_unit": 45000},
        {"id": 3, "code": "TOMATO", "name": "Tomato Paste",
            "category": "canned", "uom": "kg", "cost_per_unit": 18000},
        {"id": 4, "code": "MOZZ", "name": "Mozzarella Cheese",
            "category": "dairy", "uom": "kg", "cost_per_unit": 85000},
        {"id": 5, "code": "PARM", "name": "Parmesan Cheese",
            "category": "dairy", "uom": "kg", "cost_per_unit": 120000},
        {"id": 6, "code": "PEPP", "name": "Pepperoni",
            "category": "meat", "uom": "kg", "cost_per_unit": 95000},
        {"id": 7, "code": "HAM", "name": "Ham", "category": "meat",
            "uom": "kg", "cost_per_unit": 75000},
        {"id": 8, "code": "CHICK", "name": "Chicken Breast",
            "category": "meat", "uom": "kg", "cost_per_unit": 45000},
        {"id": 9, "code": "BEEF", "name": "Ground Beef",
            "category": "meat", "uom": "kg", "cost_per_unit": 65000},
        {"id": 10, "code": "OLIVE", "name": "Olive Oil",
            "category": "oils", "uom": "l", "cost_per_unit": 55000},
        {"id": 11, "code": "ONION", "name": "Onion",
            "category": "produce", "uom": "kg", "cost_per_unit": 5000},
        {"id": 12, "code": "GARLIC", "name": "Garlic",
            "category": "produce", "uom": "kg", "cost_per_unit": 15000},
        {"id": 13, "code": "PEPPER", "name": "Bell Pepper",
            "category": "produce", "uom": "kg", "cost_per_unit": 12000},
        {"id": 14, "code": "MUSHROOM", "name": "Mushrooms",
            "category": "produce", "uom": "kg", "cost_per_unit": 25000},
        {"id": 15, "code": "OLIVES", "name": "Black Olives",
            "category": "canned", "uom": "kg", "cost_per_unit": 35000},
        {"id": 16, "code": "PINEAP", "name": "Pineapple",
            "category": "canned", "uom": "kg", "cost_per_unit": 22000},
        {"id": 17, "code": "BASIL", "name": "Fresh Basil",
            "category": "produce", "uom": "kg", "cost_per_unit": 40000},
        {"id": 18, "code": "OREGANO", "name": "Oregano",
            "category": "spices", "uom": "kg", "cost_per_unit": 80000},
        {"id": 19, "code": "SALT", "name": "Salt",
            "category": "spices", "uom": "kg", "cost_per_unit": 2000},
        {"id": 20, "code": "SUGAR", "name": "Sugar",
            "category": "dry_goods", "uom": "kg", "cost_per_unit": 10000},
        {"id": 21, "code": "BOX_S", "name": "Pizza Box Small",
            "category": "packaging", "uom": "pc", "cost_per_unit": 1500},
        {"id": 22, "code": "BOX_M", "name": "Pizza Box Medium",
            "category": "packaging", "uom": "pc", "cost_per_unit": 2000},
        {"id": 23, "code": "BOX_L", "name": "Pizza Box Large",
            "category": "packaging", "uom": "pc", "cost_per_unit": 2500},
        {"id": 24, "code": "NAPKIN", "name": "Napkins",
            "category": "supplies", "uom": "pack", "cost_per_unit": 8000},
    ]

    suppliers = [
        {"id": 1, "code": "FLOUR_UZ", "name": "Toshkent Don Kombinati",
            "category": "dry_goods", "contact": "+998712345001"},
        {"id": 2, "code": "DAIRY_UZ", "name": "Lakto Milk",
            "category": "dairy", "contact": "+998712345002"},
        {"id": 3, "code": "MEAT_UZ", "name": "Chorsu Meat Market",
            "category": "meat", "contact": "+998712345003"},
        {"id": 4, "code": "PRODUCE_UZ", "name": "Qorovulbozor",
            "category": "produce", "contact": "+998712345004"},
        {"id": 5, "code": "IMPORT_IT", "name": "Italia Import",
            "category": "imported", "contact": "+998712345005"},
        {"id": 6, "code": "PACK_UZ", "name": "Tara Servis",
            "category": "packaging", "contact": "+998712345006"},
        {"id": 7, "code": "OIL_UZ", "name": "Buxoro Oil",
            "category": "oils", "contact": "+998712345007"},
        {"id": 8, "code": "SPICE_UZ", "name": "Samarkand Spices",
            "category": "spices", "contact": "+998712345008"},
        {"id": 9, "code": "CANNED_UZ", "name": "Konserva Zavodi",
            "category": "canned", "contact": "+998712345009"},
    ]

    inventory_tables = {
        "08_ingredients": ingredients,
        "08_suppliers": suppliers
    }

    for table_name, data in inventory_tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            # Автоматически берем заголовки столбцов из данных
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(
        f"  ✓ Done: ingredients={len(ingredients)}, suppliers={len(suppliers)}")


def generate_module_09_deliveries(all_orders, employees):
    print("\n[9/11] Generating Deliveries...")

    delivery_orders = [o for o in all_orders if o["order_type"] == "delivery"]
    courier_ids = [e["id"] for e in employees if e["position_id"] == 12]

    deliveries = []
    for order in delivery_orders:
        deliveries.append({
            "id": order["id"],
            "order_id": order["id"],
            "branch_id": order["branch_id"],
            "courier_id": random.choice(courier_ids) if courier_ids else random.randint(1, 100),
            "status": "delivered" if order["status"] == "completed" else "cancelled",
            "distance_km": round(random.uniform(0.5, 8.0), 1),
            "promised_minutes": random.randint(30, 60),
            "actual_minutes": random.randint(25, 70) if order["status"] == "completed" else "",
            "delivery_fee": order["delivery_fee"],
            "customer_rating": random.choices([3, 4, 5, ""], weights=[5, 20, 60, 15])[0] if order["status"] == "completed" else "",
        })

    with open(OUTPUT_DIR + "/09_deliveries.csv", "w", newline="", encoding="utf-8") as f:
        f.write("# MODULE 9: DELIVERIES\n")
        f.write("# Total: " + str(len(deliveries)) + " records\n\n")
        writer = csv.DictWriter(f, fieldnames=list(deliveries[0].keys()))
        writer.writeheader()
        writer.writerows(deliveries)

    print("  Done: deliveries=" + str(len(deliveries)))


def generate_module_10_marketing():
    print("\n[10/11] Generating Marketing & Promotions...")

    promo_codes = [
        {"id": 1, "code": "WELCOME10", "name": "Welcome 10%", "discount_type": "percent",
            "discount_value": 10, "start_at": "2015-01-01", "end_at": "2027-12-31"},
        {"id": 2, "code": "NAVROZ25", "name": "Navroz Special", "discount_type": "percent",
            "discount_value": 25, "start_at": "2023-03-18", "end_at": "2023-03-25"},
        {"id": 3, "code": "HAYIT20", "name": "Hayit Discount", "discount_type": "percent",
            "discount_value": 20, "start_at": "2023-04-20", "end_at": "2023-04-25"},
        {"id": 4, "code": "FREEDEL", "name": "Free Delivery", "discount_type": "free_delivery",
            "discount_value": 0, "start_at": "2020-03-15", "end_at": "2020-06-30"},
        {"id": 5, "code": "FAMILY30", "name": "Family Combo Deal", "discount_type": "fixed",
            "discount_value": 30000, "start_at": "2022-01-01", "end_at": "2027-12-31"},
        {"id": 6, "code": "APP15", "name": "App Exclusive", "discount_type": "percent",
            "discount_value": 15, "start_at": "2019-06-01", "end_at": "2027-12-31"},
        {"id": 7, "code": "LOYALTY20", "name": "Gold Member", "discount_type": "percent",
            "discount_value": 20, "start_at": "2018-01-01", "end_at": "2027-12-31"},
        {"id": 8, "code": "SUMMER15", "name": "Summer Special", "discount_type": "percent",
            "discount_value": 15, "start_at": "2024-06-01", "end_at": "2024-08-31"},
    ]

    campaigns = [
        {"id": 1, "name": "Grand Opening 2015", "type": "brand_awareness", "channel": "offline",
            "start_at": "2015-01-01", "end_at": "2015-03-31", "budget": 50000000},
        {"id": 2, "name": "Instagram Launch", "type": "acquisition", "channel": "instagram",
            "start_at": "2017-06-01", "end_at": "2017-12-31", "budget": 30000000},
        {"id": 3, "name": "App Download Campaign", "type": "acquisition", "channel": "facebook",
            "start_at": "2019-06-01", "end_at": "2019-09-30", "budget": 100000000},
        {"id": 4, "name": "Pandemic Delivery Push", "type": "retention", "channel": "sms",
            "start_at": "2020-03-15", "end_at": "2020-06-30", "budget": 80000000},
        {"id": 5, "name": "TikTok Viral Campaign", "type": "brand_awareness", "channel": "tiktok",
            "start_at": "2022-01-01", "end_at": "2022-12-31", "budget": 150000000},
        {"id": 6, "name": "Telegram Bot Launch", "type": "product_launch", "channel": "telegram",
            "start_at": "2023-03-01", "end_at": "2023-06-30", "budget": 60000000},
        {"id": 7, "name": "Kazakhstan Expansion", "type": "brand_awareness", "channel": "google",
            "start_at": "2026-01-01", "end_at": "2026-06-30", "budget": 500000000},
    ]

    marketing_tables = {
        "10_promo_codes": promo_codes,
        "10_campaigns": campaigns
    }

    for table_name, data in marketing_tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            # fieldnames берем из ключей первого словаря в списке
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(
        f"  ✓ Done: promo_codes={len(promo_codes)}, campaigns={len(campaigns)}")


def generate_module_11_bi_dimensions():
    print("\n[11/11] Generating BI Dimensions...")

    dim_dates = []
    current = datetime(2015, 1, 1)
    end = datetime(2027, 12, 31)

    while current <= end:
        year = current.year
        is_holiday = False
        holiday_name = ""
        is_ram = False

        for (h_month, h_day), (name, _, duration) in FIXED_HOLIDAYS.items():
            hs = datetime(year, h_month, h_day)
            if hs <= current < hs + timedelta(days=duration):
                is_holiday = True
                holiday_name = name
                break

        if not is_holiday and year in ISLAMIC_HOLIDAYS:
            for holiday in ISLAMIC_HOLIDAYS[year]:
                if len(holiday) == 4 and holiday[3] is not None:
                    name, start, duration, _ = holiday
                    if start <= current < start + timedelta(days=duration):
                        is_holiday = True
                        holiday_name = name
                        break
                elif holiday[0] == "Ramadan":
                    if holiday[1] <= current < holiday[1] + timedelta(days=holiday[2]):
                        is_ram = True

        dim_dates.append({
            "date_key": current.strftime("%Y%m%d"),
            "full_date": current.strftime("%Y-%m-%d"),
            "year": current.year,
            "quarter": (current.month - 1) // 3 + 1,
            "month": current.month,
            "month_name": current.strftime("%B"),
            "week": current.isocalendar()[1],
            "day": current.day,
            "day_name": current.strftime("%A"),
            "day_of_week": current.weekday() + 1,
            "is_weekend": current.weekday() >= 5,
            "is_holiday": is_holiday,
            "holiday_name": holiday_name,
            "is_ramadan": is_ram,
        })
        current += timedelta(days=1)

    dim_times = []
    for hour in range(24):
        for q in range(4):
            minute = q * 15
            if 11 <= hour <= 14:
                day_part = "Lunch"
            elif 17 <= hour <= 21:
                day_part = "Dinner"
            elif 6 <= hour <= 10:
                day_part = "Morning"
            elif hour >= 22 or hour <= 5:
                day_part = "Night"
            else:
                day_part = "Afternoon"

            dim_times.append({
                "time_key": hour * 100 + minute,
                "hour": hour,
                "minute": minute,
                "time_string": str(hour).zfill(2) + ":" + str(minute).zfill(2),
                "hour_12": hour if hour <= 12 else hour - 12,
                "am_pm": "AM" if hour < 12 else "PM",
                "day_part": day_part,
                "is_peak": (11 <= hour <= 14) or (18 <= hour <= 21),
            })

    bi_tables = {
        "11_dim_date": dim_dates,
        "11_dim_time": dim_times
    }

    for table_name, data in bi_tables.items():
        with open(f"{OUTPUT_DIR}/{table_name}.csv", "w", newline="", encoding="utf-8") as f:
            # fieldnames автоматически подхватываются из данных
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)

    print(f"  ✓ Done: dim_date={len(dim_dates)}, dim_time={len(dim_times)}")

# ============================================================================
# MAIN
# ============================================================================


def main():
    print("=" * 70)
    print("  AJOYIB PIZZA - COMPLETE DATA GENERATOR")
    print("  Generating 2015-2026 data with Uzbek holidays & seasonality")
    print("=" * 70)

    start_time = time.time()

    branches = generate_module_01_core()
    generate_module_02_menu()
    all_orders = generate_module_03_05_transactions()
    customers = generate_module_06_customers(all_orders)
    employees = generate_module_07_hr(branches)
    generate_module_08_inventory()
    generate_module_09_deliveries(all_orders, employees)
    generate_module_10_marketing()
    generate_module_11_bi_dimensions()

    elapsed = time.time() - start_time

    print("\n" + "=" * 70)
    print("  GENERATION COMPLETE!")
    print("=" * 70)
    print("\n  Output directory: " + os.path.abspath(OUTPUT_DIR))
    print("  Total time: " + str(round(elapsed, 1)) +
          " seconds (" + str(round(elapsed/60, 1)) + " minutes)")
    print("\n  Generated files:")
    for i in range(1, 12):
        print("    - " + str(i).zfill(2) + "_*.csv")

    print("\n" + "-" * 70)
    print("  KEY FEATURES:")
    print("  * Uzbek holidays: Navroz +45%, Hayit +35%, Independence Day +30%")
    print("  * Ramadan effects: Offline -40%, Online +20%")
    print("  * Seasonality: Summer +15%, January +15%")
    print("  * Channel evolution: 2015 POS only -> 2020+ online boom")
    print("  * Market basket patterns for realistic order composition")
    print("-" * 70)
    print("\n  Ready to import into Power BI!")


if __name__ == "__main__":
    main()
