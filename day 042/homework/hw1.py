# 1. შექმენით nested list სახელად students, რომელშიც შეინახავთ 4 მოსწავლის სახელს და 
# თითოეულის 3 საყვარელ საგანს. გამოიტანეთ ტერმინალში მესამე მოსწავლის ყველა საგანი და 
# პირველი მოსწავლის მეორე საგანი.

students = {
    "gio": ["biology", "sport", "art"],
    "levani": ["music", "geography", "history"],
    "saba": ["sport", "math", "georgian"],
    "nika": ["chemistery", "art", "history"]
}

print(students["levani"])
print(students["gio"][1])