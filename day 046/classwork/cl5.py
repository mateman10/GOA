# 5. შექმენით ფუნქცია სახელად find_max, რომელსაც გადაეცემა სამი რიცხვი. 
# ფუნქციამ უნდა შეამოწმოს if პირობით რომელი რიცხვია ყველაზე დიდი და დააბრუნოს იგი.

def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > c and b > a:
        return b
    else:
        return c

print(find_max(15, 25, 20))