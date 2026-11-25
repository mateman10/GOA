# 2. შექმენით nested dictionary სახელად school, რომელშიც შეინახავთ სკოლის ინფორმაციას. 
# მას უნდა ჰქონდეს student, teacher და classroom ობიექტები. თითოეულ ობიექტში შეინახეთ 
# მინიმუმ 3 ინფორმაცია. გამოიტანეთ ტერმინალში ყველა ობიექტის მონაცემები.

school = {
    "student": {
        "info1": 1,
        "info2": 2,
        "info3": 3,
    },
    "teacher": {
            "info4": 4,
            "info5": 5,
            "info6": 6,
        },
    "classroom": {
            "info7": 7,
            "info8": 8,
            "info9": 9,
        }
}


print(school)