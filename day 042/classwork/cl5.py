# 5. შექმენით nested dictionary სახელად library, რომელშიც შეინახავთ 3 წიგნის ინფორმაციას. 
# თითოეულ წიგნს უნდა ჰქონდეს title, author, pages და available მონაცემები. დაამატეთ მეოთხე წიგნი,
#  შემდეგ for ციკლების გამოყენებით გადაუარეთ ყველა წიგნს და გამოიტანეთ თითოეული წიგნის ყველა 
# ინფორმაცია. ასევე შექმენით nested list სახელად grades, რომელშიც შეინახავთ 3 მოსწავლის ქულებს 
# და for ციკლების გამოყენებით გამოიტანეთ ყველა მოსწავლის ყველა ქულ

library = {
    "book1": {
        "title": "ვეფხისტყაოსანი",
        "author": "შოთა რუსთაველი",
        "pages": 320,
        "available": True
    },
    "book2": {
        "title": "1984",
        "author": "ჯორჯ ორუელი",
        "pages": 328,
        "available": False
    },
    "book3": {
        "title": "ალქიმიკოსი",
        "author": "პაულო კოელიო",
        "pages": 208,
        "available": True
    }
}


library["book4"] = {
    "title": "ჰარი პოტერი",
    "author": "როულინგი",
    "pages": 350,
    "available": True
}


for name, info in library.items():
    print(name, info)





grades = {
    "gio": [95, 88, 92, 100],
    "mate": [78, 84, 80, 76],
    "luka": [90, 91, 89, 94]
}


for name, grade in grades.items():
    print(name, grade)
        