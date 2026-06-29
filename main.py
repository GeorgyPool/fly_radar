from src.fly_info import CoordinateCountry, Aircraft
from src.plane import PlaneInfo
from src.recording_to_class_plane import recording_plane

user_country = CoordinateCountry("Canada")
user_fly = Aircraft(*user_country.get_api())
rec = recording_plane(user_fly.get_api())
done = PlaneInfo(rec)
print(done.get_info())
