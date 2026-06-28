from src.fly_info import CoordinateCountry, Aircraft

user_country = CoordinateCountry("Canada")
user_fly = Aircraft(*user_country.get_api())
print(user_fly.get_api())
