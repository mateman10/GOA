# 4. შექმენით nested list სახელად movies, რომელშიც შეინახავთ 4 ფილმის ინფორმაციას. 
# თითოეულ ფილმს უნდა ჰქონდეს სახელი, გამოშვების წელი, რეიტინგი და ჟანრი. 
# შეცვალეთ პირველი ფილმის რეიტინგი და მესამე ფილმის გამოშვების წელი. გამოიტანეთ საბოლოო სია.

movies = {
    "movie1": {
        "name": "40 Acres",
        "release_date": 2025,
        "rating": "5/5 stars",
        "Genre": "Drama"
    },
    "movie2": {
        "name": "The Mosquito Bowl",
        "release_date": 2026,
        "rating": "69%",
        "Genre": "Drama"
    },
    "movie3": {
        "name": "Blade Runner 2099",
        "release_date": 2026,
        "rating": "44%",
        "Genre": "Sci-Fi & Fantasy"
    },
}

movies["movie1"][2] = "4/5 stars"

movies["movie3"][1] = 1029


print(movies)