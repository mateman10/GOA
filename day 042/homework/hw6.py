# 6. შექმენით nested list სახელად teams, რომელშიც შეინახავთ 3 გუნდის სახელს და თითოეულ გუნდში 
# 4 მოთამაშის სახელს. დაამატეთ ერთი მოთამაშე მეორე გუნდში, წაშალეთ ერთი მოთამაშე მესამე გუნდიდან 
# და გამოიტანეთ ყველა გუნდის შემადგენლობა for ციკლების გამოყენებით.


teams = [
    ["margveti", "giorgi", "saba", "levani", "lado"],
    ["barcelona", "yamal", "me", "levani", "saba"],
    ["psg", "kvara", "kide kvara", "dembele", "barcola"]
]

teams[1].append("ronaldo")

teams[2].remove("kide kvara")

for team in teams:
    print(team[0])
    for player in team[1:]:
        print(player)