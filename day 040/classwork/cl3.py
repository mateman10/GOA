# შექმენით სპორტსმენის Dictionary, რომელშიც შეინახავთ მის სახელს, 
# ასაკს, სპორტის სახეობასა და მიღწევებს. გამოიყენეთ ციკლი, რათა 
# დაბეჭდოთ Dictionaryში არსებული ყველა გასაღები ცალ-ცალკე. 
# შემდეგ დაითვალეთ, რამდენი გასაღებია Dictionary.

sportsman = {
    "name": "giorgi",
    "age": 15,
    "sport type": "judo",
    "grade": 10,
    "Achievement": "world champion"
}
for i in sportsman:
    print(i)
print(len(sportsman.keys()))