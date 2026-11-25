# 7. შექმენით nested dictionary სახელად university, რომელშიც იქნება faculty1, faculty2 და faculty3 
# ობიექტები. თითოეულ ფაკულტეტს უნდა ჰქონდეს სახელი, სტუდენტების რაოდენობა და მიმართულებები 
# (directions). შეცვალეთ მეორე ფაკულტეტის სტუდენტების რაოდენობა და დაამატეთ ახალი მიმართულება 
# პირველ ფაკულტეტზე. გამოიტანეთ ყველა ინფორმაცია ჩაშენებული for ციკლების გამოყენებით.


university = {
    "faculty1": {
        "name": "a",
        "student_quantity": 30,
        "directions": "computer science"
    },
    "faculty2": {
        "name": "b",
        "student_quantity": 20,
        "directions": "medical"
    },
    "faculty3": {
        "name": "c",
        "student_quantity": 30,
        "directions": "Architecture"
    },
}

university["faculty2"][1] = 15

university["faculty1"]["directions"] = "Laziness"

for i, j in university.items():
    print(j)