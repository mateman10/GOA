# 4. შექმენით ფუნქცია სახელად check_age, რომელსაც გადაეცემა მომხმარებლის ასაკი. 
# თუ ასაკი 18 ან მეტია, ფუნქციამ დააბრუნოს "Adult", სხვა შემთხვევაში დააბრუნოს "Minor".

def check_age(age):
    if age >= 18:
        print("Adult")
    else:
        print("Minor")

check_age(15)
