# 5. შექმენით nested dictionary სახელად store, რომელშიც შეინახავთ 3 კატეგორიის ინფორმაციას: 
# electronics, clothes და food. თითოეულ კატეგორიაში დაამატეთ მინიმუმ 3 პროდუქტი თავისი ფასით. 
# დაამატეთ ახალი პროდუქტი electronics კატეგორიაში და შეცვალეთ food კატეგორიაში არსებული 
# ერთი პროდუქტის ფასი. for ციკლების გამოყენებით გამოიტანეთ ყველა კატეგორიის პროდუქტი და ფასი.

store = {
    "electronics": {
        "phone": 400,
        "pc": 2000,
        "console": 1000
    },
    "clothes": {
        "T-shirt": 40,
        "pants": 20,
        "boots": 10
    },
    "food": {
        "shawarma": 14,
        "kninkhali": 2,
        "khachapuri": 10
    },
}

store["electronics"]["tablet"] = 400

store["food"]["khachapuri"] = 12

for i, j in store.items():
    print(i, j)