# 2. შექმენით nested dictionary სახელად company, რომელშიც იქნება employee1, employee2 
# და employee3 ობიექტები. თითოეულ თანამშრომელს შეუნახეთ name, age, salary და position. 
# გამოიტანეთ ტერმინალში თითოეული თანამშრომლის ინფორმაცია for ციკლის გამოყენებით.

company = {
    "employee1": {
        "name": "salome",
        "age": 45,
        "salary": "$2.3",
        "position": "manager"
    },
    "employee2": {
        "name": "giorgi",
        "age": 15,
        "salary": "$2003",
        "position": "consultant"
        },
    "employee3": {
        "name": "nika",
        "age": 99,
        "salary": "$1.3",
        "position": "CEO"
    },
    
}

for employee, info in company.items():
    print(employee, info)