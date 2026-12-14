# 7. შექმენით გლობალური ცვლადი temperature, რომელშიც შეინახავთ ტემპერატურას. 
# შექმენით ფუნქცია, რომელშიც შექმნით ლოკალურ ცვლადს difference. 
# ფუნქციამ უნდა გამოითვალოს და გამოიტანოს ტემპერატურისა და difference-ის ჯამი.

temperature = 30

def function():
    difference = 40
    global temperature
    print(temperature + difference)

function()