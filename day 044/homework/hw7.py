# დაწერეთ ფუნქცია, რომელიც მიიღებს რიცხვს და დააბრუნებს მის ფაქტორიალს. მაგალითად, 5-ის ფაქტორიალია 120.

def function(number):
    return number * (number - 1) * (number - 2) * (number - 3) * (number - 4)

print(function(5))