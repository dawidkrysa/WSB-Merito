# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import matplotlib.pyplot as plt
import numpy as np

# Best Hotels. Travel + Leisure magazine provides an annual list of the 500
# best hotels in the world. The magazine provides a rating for each hotel
# along with a brief description that includes the size of the hotel,
# amenities, and the cost per night for a double room. A sample of 12 of the
# top-rated hotels in the United States follows.
#
# a. What is the mean number of rooms?
# b. What is the mean cost per night for a double room?
# c. Develop a scatter diagram with the number of rooms on the horizontal axis
#    and the cost per night on the vertical axis. Does there appear to be a
#    relationship between the number of rooms and the cost per night? Discuss.
# d. What is the sample correlation coefficient? What does it tell you about
#    the relationship between the number of rooms and the cost per night for
#    a double room? Does this appear reasonable? Discuss.

hotel = np.array(
    [
        "Boulders Resort & Spa",
        "Disney's Wilderness Lodge",
        "Four Seasons Hotel Beverly Hills",
        "Four Seasons Hotel",
        "Hay-Adams",
        "Inn on Biltmore Estate",
        "Loews Ventana Canyon Resort",
        "Mauna Lani Bay Hotel",
        "Montage Laguna Beach",
        "Sofitel Water Tower",
        "St. Regis Monarch Beach",
        "The Broadmoor",
    ]
)

location = np.array(
    [
        "Phoenix, AZ",
        "Orlando, FL",
        "Los Angeles, CA",
        "Boston, MA",
        "Washington, DC",
        "Asheville, NC",
        "Phoenix, AZ",
        "Island of Hawaii",
        "Laguna Beach, CA",
        "Chicago, IL",
        "Dana Point, CA",
        "Colorado Springs, CO",
    ]
)

# Liczba pokoi w hotelu
rooms = np.array(
    [
        220,
        727,
        285,
        273,
        145,
        213,
        398,
        343,
        250,
        414,
        400,
        700,
    ]
)

# Koszt za noc w pokoju dwuosobowym (w dolarach)
cost_per_night = np.array(
    [
        499,
        340,
        585,
        495,
        495,
        279,
        279,
        455,
        595,
        367,
        675,
        420,
    ]
)


print("""---------------------------------------------------------------
a. What is the mean number of rooms?
---------------------------------------------------------------""")
mean_rooms = rooms.mean()
print(f"Mean number of rooms: {mean_rooms:.0f}")


print("""
---------------------------------------------------------------
b. What is the mean cost per night for a double room?
---------------------------------------------------------------""")
mean_cost = cost_per_night.mean()
print(f"Mean cost per night for a double room: {mean_cost:.2f} $")


print("""
---------------------------------------------------------------
c. Develop a scatter diagram with the number of rooms on the
   horizontal axis and the cost per night on the vertical axis.
   Does there appear to be a relationship between the number
   of rooms and the cost per night? Discuss.
---------------------------------------------------------------""")
# TODO
plt.scatter(rooms, cost_per_night)
plt.title("Number of rooms vs. cost per night")
plt.xlabel("Number of rooms")
plt.ylabel("Cost per night [$]")
plt.show()

print("""Wniosek:
Punkty są mocno rozproszone i nie układają się wzdłuż wyraźnej linii.
Widać co najwyżej bardzo słabą tendencję spadkową: największe hotele
(Disney's Wilderness Lodge - 727 pokoi, The Broadmoor - 700 pokoi) mają
koszt poniżej średniej, a najdroższe (St. Regis, Montage, Four Seasons
Beverly Hills) mają średnią lub małą liczbę pokoi. Jednocześnie są małe
i tanie hotele (Inn on Biltmore Estate), więc zależność jest słaba.""")


print("""
---------------------------------------------------------------
d. What is the sample correlation coefficient? What does it
   tell you about the relationship between the number of rooms
   and the cost per night for a double room? Does this appear
   reasonable? Discuss.
---------------------------------------------------------------""")
n = len(rooms)
s_xy = np.sum((rooms - mean_rooms) * (cost_per_night - mean_cost)) / (n - 1)
s_x = rooms.std(ddof=1)
s_y = cost_per_night.std(ddof=1)
r = s_xy / (s_x * s_y)

print(f"Sample covariance s_xy: {s_xy:.2f}")
print(f"Standard deviation of rooms s_x: {s_x:.2f}")
print(f"Standard deviation of cost s_y: {s_y:.2f}")
print(f"Sample correlation coefficient r: {r:.4f}")
print(f"Check with np.corrcoef: {np.corrcoef(rooms, cost_per_night)[0, 1]:.4f}")

print(f"""
Wniosek:
r = {r:.2f} oznacza słabą, ujemną zależność liniową - im więcej pokoi,
tym nieznacznie niższy koszt za noc. Wynik wydaje się życiowy:
mniejsze, bardziej ekskluzywne hotele często pobierają wyższe ceny, 
a duże hotele nastawione na masowego klienta są tańsze. Zależność jest
jednak słaba - cena zależy głównie od innych czynników (np. lokalizacja,
standard, udogodnienia), a próba liczy tylko {n} hoteli.""")
