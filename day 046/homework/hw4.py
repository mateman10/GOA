# 4. პაროლების სია — სისუსტის შემოწმება
# დაწერე ფუნქცია check_passwords(password_list), რომელიც ციკლით გაივლის პაროლების სიას და თითოეულისთვის (if/elif/else-ით) დაბეჭდავს: "სუსტია" (8 სიმბოლოზე ნაკლები), "საშუალოა" (8+ სიმბოლო, მაგრამ ციფრი არ აქვს), ან "ძლიერია" (8+ სიმბოლო და ციფრიც აქვს).

def check_passwords(password_list) :
    for i in password_list :
        if len(i) < 8 :
            print(f"{i} - სუსტი")
        else :
            for j in i :
                if j.isdigit() :
                    print(f"{i} - ძლიერია")
                    break
            else :
                print(f"{i} - საშუალოა")


check_passwords(["haha","hihihihihiihih123","asklklscsrcdfskcdfgskjcer"])