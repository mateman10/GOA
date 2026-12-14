# 3. ავტობუსის ბილეთის ფასი
# დაწერე ფუნქცია ticket_prices(ages), რომელსაც გადაეცემა მგზავრების ასაკების სია. ციკლით გაიარე თითოეული და დაადგინე ფასი: 0-6 წლამდე — უფასო, 7-17 — 5 ლარი, 18-64 — 10 ლარი, 65+ — 3 ლარი. დააბრუნე ჯამური თანხა.

def ticket_prices(age) :
    price = 0
    for i in age :
        if i >= 0 and i <= 6 :
            price += 0
        elif i >= 7 and i <= 17 :
            price += 5
        elif i >= 18 and i <= 64 :
            price += 10
        else :
            price += 3
    return price

print(ticket_prices([5,11,15,57,77]))