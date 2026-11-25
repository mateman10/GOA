# 3. შექმენით nested dictionary სახელად game, რომელშიც შეინახავთ თამაშის ინფორმაციას. 
# მას უნდა ჰქონდეს player და weapon ობიექტები. player-ში შეინახეთ მოთამაშის სახელი, 
# level და health, ხოლო weapon-ში იარაღის სახელი, damage და rarity. შეცვალეთ 
# მოთამაშის level, health და იარაღის damage. საბოლოოდ გამოიტანეთ განახლებული ინფორმაცია.

game = {
    "player": {
        "name": "mate",
        "level": 2,
        "health": 87,
    },
    "weapon": {
            "name": "ak47",
            "damage": 92,
            "rarity": "rare",
        }
}

game["player"][1] = 55

game["player"][2] = 5

game["weapon"][1] = 40

print(game)