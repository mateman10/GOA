# შექმენით Dictionary, რომელშიც შეინახავთ 5 მოსწავლის სახელსა და მათ ქულებს. 
# ციკლის გამოყენებით გადაუარეთ ყველა მნიშვნელობას და დაბეჭდეთ თითოეული ქულა. 
# შემდეგ გამოთვალეთ ყველა ქულის ჯამი და საშუალო არითმეტიკული.

student = {
    "giorgi": 10,
    "lasha": 15,
    "mate": 7,
    "luka": 11,
    "nika": 20,
}

total = 0

for name in student:
    print(student[name])
    total = total + student[name]

average = total / 5

print("ქულების ჯამი:", total)
print("საშუალო არითმეტიკული:", average)