# შექმენით მაღაზიის Dictionary, რომელშიც შეინახავთ 5 პროდუქტის სახელსა და ფასს. 
# მომხმარებელს შემოაყვანინეთ ახალი პროდუქტების სახელები და ფასები და დაამატეთ 
# ისინი არსებულ ობიექტში. საბოლოოდ დაბეჭდეთ განახლებული Dictionary.

shop = {
    "rubic cube": 50,
    "chess board": 70,
    "T-shirt": 15,
    "pen": 1,
    "pencil": 2,
}

new_name = input("type a new name: ")
new_price = input("type a new price: ")
    

shop[new_name] = new_price

print(shop)
