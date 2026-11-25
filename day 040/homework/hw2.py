# შექმენით კომპიუტერის ნაწილების Dictionary, რომელშიც შეინახავთ პროცესორის, ვიდეო ბარათის, 
# ოპერატიული მეხსიერებისა და SSD-ის მონაცემებს. მომხმარებელს შემოაყვანინეთ ახალი ნაწილების 
# მონაცემები და განაახლეთ არსებული Dictionary. ბოლოს დაბეჭდეთ განახლებული ინფორმაცია.

computer = {
    "cpu": "i5 13th",
    "gpu": "rtx 4060 ti",
    "ssd": "1TB",
    "ram": 32
}

for key, value in computer.items():
    new_value = input("შეიყვანე ახალი: ")
    computer[key] = new_value

print(computer)

