# 1. ნიშნების საშუალო და შეფასება
# დაწერე ფუნქცია grade_report(scores), რომელიც იღებს ნიშნების სიას. ციკლით გაიარე ყველა ნიშანი და დაითვალე ჯამი; ბოლოს, საშუალოს მიხედვით დააბრუნე შეფასება: 

def grade_report(scores) : 
    jami = 0
    for i in scores :
        jami += i
    if jami >= 91 :
        return "A"
    elif jami >= 81 and jami <= 90 : 
        return "B"
    elif jami >= 71 and jami <= 80 : 
        return "C"
    else :
        return "F"
    



print(grade_report([1,2,3,4,5]))

# 91+ "A", 81-90 "B", 71-80 "C", 70-ზე ნაკლები "F".