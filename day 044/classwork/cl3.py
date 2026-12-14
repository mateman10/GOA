# 3.დაწერე ფუნქცია რომელიც აბრუნებს სამი რიცხვიდან ყველაზე დიდის (არ გამოიყენო max-ი)

def something(a, b, c):
    if a > b and a > c:
        return(a)
    elif b > a and b > c:
        return(b)
        
    else: return(c)


print(something(15, 20, 55))