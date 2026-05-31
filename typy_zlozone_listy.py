
#
# miasta = ["Warszawa","Ełk","Kraków","Wrocław","Katowice","Ełk"]
#
# pierwszy = miasta[0]
# ostatni = miasta[-1]
# zakres = miasta[0:3]
#
# ilosc_wystapien = miasta.count("Ełk")
# usuniety_element = miasta.pop()
# miasta.append("Szczecin")
# miasta.insert(1,"Gdańsk")
# miasta.remove("Kraków")
# miasta.reverse()
# miasta.sort(reverse=True)
#
# print(miasta)

nums = [
    [1, 2, 3], #0
    [4, 5, 6], #1
    [7, 8, 9], #2
]

# print( nums[2][0] )
# print( nums[1][-1] )

# List comprehension lub to samo za pomocą metody map

imiona = ["Anna","Kasia","Jan","John"]
liczby = [3,4,5,6]

duze_imiona = [x.upper() for x in imiona]
powitanie = [f"Witaj {x}" for x in imiona]
potegowanie = [x**2 for x in liczby]

# print(imiona)
# print(duze_imiona)
# print(powitanie)
print(liczby)
print(potegowanie)