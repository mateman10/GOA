# შექმენით ბიბლიოთეკის Dictionary, რომელშიც შეინახავთ 5 წიგნის სახელსა და მათ გვერდების 
# რაოდენობას. მომხმარებელს შემოაყვანინეთ წიგნის სახელი და მოძებნეთ მისი გვერდების რაოდენობა. 
# თუ წიგნი არ არსებობს, გამოიტანეთ შესაბამისი შეტყობინება. ბოლოს დაბეჭდეთ ყველა წიგნის სახელი.


libray = {
    "Brave New World": 288,
    "The Hobbit": 310,
    "Crime and Punishment": 671,
    "To Kill a Mockingbird": 281,
    "The Alchemist": 208,
}

user = input('type a book name: ')

print(libray.get(user, "not exists"))

print(libray.keys())