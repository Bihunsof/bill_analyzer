from enum import Enum


class Category(Enum):
    FOOD = "jedzenie"
    HEALTH = "zdrowie"
    TRANSPORT = "transport"
    HOME = "dom"
    EDUCATION = "edukacja"
    ENTERTAINMENT = "rozrywka"
    BILLS = "rachunki"
    CLOTHES = "ubrania"
    OTHER = "inne"

CATEGORY_MENU = {
    "1": Category.FOOD,
    "2": Category.HEALTH,
    "3": Category.TRANSPORT,
    "4": Category.HOME,
    "5": Category.EDUCATION,
    "6": Category.ENTERTAINMENT,
    "7": Category.BILLS,
    "8": Category.CLOTHES,
    "9": Category.OTHER
}