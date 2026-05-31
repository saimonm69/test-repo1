# # 1. Napisz funkcję, która przyjmuje 3 parametry i mnoży je przez siebie
#
# def mnozenie_trzech_liczb(pierwsza: float | int, druga: float | int, trzecia: float | int):
#     wynik = pierwsza * druga * trzecia
#     return wynik
#
# mno1 = mnozenie_trzech_liczb(1, 2, 3)
# mno2 = mnozenie_trzech_liczb(2,3,4)
#
# print (mno1)
# print (mno2)
#
# # 2. Napisz funkcję, która przyjmuje dwa parametry - imie i miasto uczestnika, wyświetl powitanie
#
# def powitanie_uczestnika(imie, miasto):
#     return f"Witaj {imie} z {miasto}"
#
# powitanie1 = powitanie_uczestnika("Szymon", "Czechowice")
# powitanie2 = powitanie_uczestnika("Jan", "Warszawa")
#
# print(powitanie1)
# print(powitanie2)
#
# # 3. Napisz funkcję, która przelicza stopnie kelvina na stopnie celsjusza
# def z_kelvina_na_stopnie(kelvin):
#     return round(kelvin - 273.15, 2)
#
# wart1 = z_kelvina_na_stopnie(373)
# wart2 = z_kelvina_na_stopnie(300)
#
# print(wart1)
# print(wart2)
#
# # 4. Napisz funkcję, która oblicza pole trójkąta :)
#
# def pole_trojkata(a, h):
#     wynik = (a * h) / 2
#     return wynik
#
# troj1 = pole_trojkata(2, 4)
# troj2 = pole_trojkata(2.5, 4)
#
# print(troj1)
# print(troj2)
#

#1 lambda

# mnozenie = lambda a, b, c: a * b * c
#
# mno1 = mnozenie(1, 2, 3)
# mno2 = mnozenie(2, 3, 4)
# print(mno1)
# print(mno2)

#2 lambda

# powitanie = lambda imie, miasto: f"Witaj {imie} z {miasto}"
#
# hej = powitanie("Szymon", "Katowice")
# print(hej)

# #3 lamba
# z_kelv_na_cels = lambda kelvina: round(kelvina - 273.15, 2)
#
# wynik = z_kelv_na_cels(300)
# print(wynik)

#4 lambda

# pole_troj = lambda a, h: (a * h)/2
# wynik = pole_troj(2.5, 4)
#
# print(wynik)

