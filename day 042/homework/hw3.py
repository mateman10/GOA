# 3. შექმენით nested dictionary სახელად player, რომელშიც შეინახავთ მოთამაშის ინფორმაციას. 
# მას უნდა ჰქონდეს profile, stats და inventory ობიექტები. profile-ში შეინახეთ სახელი და ქვეყანა, 
# stats-ში level და score, ხოლო inventory-ში 3 ნივთი. შეცვალეთ მოთამაშის score, 
# level და inventory-ში ერთ-ერთი ნივთი. საბოლოოდ გამოიტანეთ განახლებული dictionary.


player = {
    "profile": {
        "name": "giorgi",
        "country": "georgia",
    },
    "stats": {
        "level": 33,
        "score": 68
    },
    "inventory": {
        "item1": "bag",
        "item2": "pen",
        "item3": "pencil",
    }
}

player["stats"][0] = 69

player["stats"][1] = 59

player["inventory"][0] = "paper"

print(player)