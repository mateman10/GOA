# 10. შექმენით nested list სახელად games, რომელშიც შეინახავთ 3 თამაშის ინფორმაციას. 
# თითოეულ თამაშს უნდა ჰქონდეს სახელი, ფასი, მოთამაშეების რაოდენობა და ჟანრი. 
# გამოიყენეთ ჩაშენებული for ციკლები, რათა გამოიტანოთ ყველა თამაშის ყველა მონაცემი. 
# შეცვალეთ მეორე თამაშის ფასი, მესამე თამაშის მოთამაშეების რაოდენობა და პირველ 
# თამაშს დაამატეთ ახალი მონაცემი. საბოლოოდ გამოიტანეთ განახლებული სია.


games = {
    "game1": ["cs2", "free", "2M avrg", "ragebait russians"],
    "game2": ["rdr2", "20$", "500K", "peak"],
    "game3": ["gta6", "80$", "50M+", "another peak"]
}

for i, j in games.items():
    print(i, j)


print("---------------------------------")
del games["game2"][1]

games["game2"].append("25$")

del games["game3"][2]

games["game3"].append("100M+")

games["game1"].append("currently ragebaited russians: 401")

print(games)