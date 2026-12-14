# 6. შექმენით გლობალური ცვლადი counter, რომლის საწყისი მნიშვნელობა იქნება 10. 
# შექმენით ფუნქცია, რომელიც ყოველ გამოძახებაზე მის მნიშვნელობას 2-ით გაზრდის. 
# გამოიძახეთ ფუნქცია რამდენჯერმე და ყოველი გამოძახების შემდეგ გამოიტანეთ counter-ის მნიშვნელობა.

counter = 10

def function():
    global counter
    counter += 2
    print(counter)

function()
function()
function()
function()
function()