# 5. ტემპერატურის ანალიზი
# დაწერე ფუნქცია temperature_analysis(temps), რომელსაც გადაეცემა ერთი კვირის ტემპერატურების სია. ციკლით დაითვალე რამდენი დღე იყო ცხელი (25+), ზომიერი (10-24) და ცივი (10-ზე ნაკლები) და დააბრუნე სამივე რიცხვი.

def temperature_analysis(temps) :
    hot = 0
    normal = 0
    cold = 0
    for i in temps :
        if i < 10 :
            cold += 1
        elif i >= 10 and i <= 24 :
            normal += 1
        else :
            hot += 1
    print("----------ამინდი----------")
    print(f"ცხელი დღეები : {hot}")
    print(f"ნორმალური დღეები : {normal}")
    print(f"ცივი დღეები : {cold}")
    print("--------------------------")

temperature_analysis([2,10,60,70,30,300,5])