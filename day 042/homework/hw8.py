# 8. შექმენით nested list სახელად orders, რომელშიც შეინახავთ 4 შეკვეთის ინფორმაციას. 
# თითოეულ შეკვეთას უნდა ჰქონდეს შეკვეთის ID, მომხმარებლის სახელი და 3 პროდუქტი. 
# შეცვალეთ პირველი შეკვეთის მომხმარებლის სახელი, მეორე შეკვეთაში შეცვალეთ ერთი პროდუქტი 
# და მეოთხე შეკვეთაში დაამატეთ ახალი პროდუქტი. გამოიტანეთ ყველა შეკვეთა ციკლების გამოყენებით.

orders = {
    "order1": ["kdwadsadw43141fd", "giorgi", "apple", "shawarma", "chicken wings"],
    "order2": ["dwadsage14241dr", "lasha", "banana", "khachapuri", "lobiani"],
    "order3": ["aloodwadsadw145hy", "kaxa", "orange", "pizza", "lobio"],
    "order4": ["cs2cs2cs2sdka39219", "saba", "blueberry", "pizza", "xashi"]
}


orders["order1"].remove("giorgi")
orders["order1"].append("saba")


orders["order2"].remove("khachapuri")
orders["order2"].append("xarcho")


orders["order4"].append("katleti")


for i, j in orders.items():
    print(i, j)