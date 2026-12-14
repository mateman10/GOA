# 4. შექმენით გლობალური ცვლადი score, რომლის საწყისი მნიშვნელობა იქნება 50. შექმენით ფუნქცია, 
# რომელიც მიიღებს ქულას და გლობალურ ცვლადს ამ რაოდენობით გაზრდის. გამოიყენეთ global keyword.

score = 50

def function(score1):
    global score
    print(score + score1)

function(500)