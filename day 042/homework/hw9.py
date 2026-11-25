# 9. შექმენით nested dictionary სახელად library, რომელშიც შეინახავთ 3 განყოფილებას: 
# fiction, science და history. თითოეულ განყოფილებაში შეინახეთ მინიმუმ 2 წიგნი, 
# ხოლო თითოეულ წიგნს ჰქონდეს ავტორი და გვერდების რაოდენობა. დაამატეთ ახალი წიგნი 
# science განყოფილებაში, შეცვალეთ ერთ-ერთი წიგნის ავტორი და for ციკლების გამოყენებით 
# გამოიტანეთ ყველა წიგნის ინფორმაცია.

libray = {
    "fiction": {
        "book1": {
            "author": "Paulo Coelho",
            "page_quantity": 400
        },
        "book2": {
            "author": "Harper Lee",
            "page_quantity": 100
        }
        
    },
    "science": {
        "book1": {
            "author": "Eric. R. Eaton",
            "page_quantity": 450
        },
        "book2": {
            "author": "Andy Weir",
            "page_quantity": 550
        }
    },
    "history": {
        "book1": {
            "author": "David McCullough",
            "page_quantity": 200
        },
        "book2": {
            "author": "William L. Shirer",
            "page_quantity": 700
        }
    }
}

libray["science"].update({"book3": {
    "author": "Barbara W. Tuchman",
    "page_quantity": 600
}})


libray["science"]["book3"][0] = "Doris Kearns Goodwin"


for i, j in libray.items():
    print(i, j)