# 2. შექმენით გლობალური ცვლადი number. შექმენით ფუნქცია, რომელშიც შექმნით 
# ლოკალურ ცვლადს number2. შეასრულეთ ამ ორი ცვლადის შეკრება და გამოიტანეთ შედეგი.

number = 4

def function():
    global number
    number2 = 6
    print(number + number2)

function()