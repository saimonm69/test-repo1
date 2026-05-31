# #zad 1
# 1 możliwość
# # Zamień pierwszą literę w stringu na wielką literę.
# # Input: "python" → Output: "Python"
# zdanie = "python"
# duza_litera = zdanie.capitalize()
# print(duza_litera)
#
# 2 możliwość

# tekst = "python"
# # tekst[0].upper() -> podnosi pierwszą literę do wielkiej
# # tekst[1:]        -> pobiera resztę stringa od drugiego znaku
# wynik = tekst[0].upper() + tekst[1:]
# print(wynik)  # Wynik: Python


# # zad 2

# # Policz, ile razy litera "a" występuje w podanym tekście.
# # Input: "ananas" → Output: 3
#
# zdanie = "ananas"
# licz = zdanie.count("a")
#
# print(licz)

# 2 mozliwosc
# tekst = "ananas"
# licznik = 0
#
# for litera in tekst:
#     if litera == "a":
#         licznik += 1
#
# print(licznik)  # Wynik: 3
#
# # zad 3
# # Odwróć podany ciąg znaków.
# # Input: "kot" → Output: "tok"
#
# zwierze = "kot"
# odwrocony1 = zwierze[::-1]
#
# print(odwrocony1)
#
# tekst = "kot"
# odwrocony = ""
# for znak in tekst:
#     odwrocony = znak + odwrocony  # Dodajemy znak na początek nowego stringa
# print(odwrocony)


# tekst = "kot"
# # reversed() zwraca iterator, który łączymy w jeden string za pomocą .join()
# odwrocony = "".join(reversed(tekst))
# print(odwrocony)  # Wynik: tok

#  zad 4
# Sprawdź, czy podane słowo jest palindromem.
# Input: "kajak" → Output: True

# slowo = "Kajak"
# # Zamieniamy na małe litery przed porównaniem
# oczyszczone = slowo.lower()
# jest_palindromem = oczyszczone == oczyszczone[::-1]
#
# print(jest_palindromem)  # Wynik: True

# slowo = "kajak"
# palindrom = slowo[::-1]
#
# if slowo == palindrom:
#     print(f"Słowo {slowo} to palindrom bo od tyłu to również {palindrom}")
# else:
#     print(f"Słowo {slowo} to nie palindrom bo brzmi inaczej {palindrom}")

# zad 5
#  Zamień wszystkie spacje w stringu na znak myślnika.
# Input: "Ala ma kota" → Output: "Ala-ma-kota"

# zdanie_spacja = "Ala ma kota"
# zamiana_na_myslnik = zdanie_spacja.replace(" ","-")
# print(zamiana_na_myslnik)

# tekst = "Ala ma kota"
#
# # 1. Rozbijamy tekst w miejscach spacji na listę: ['Ala', 'ma', 'kota']
# slowa = tekst.split()
#
# # 2. Łączymy elementy listy myślnikiem
# wynik = "-".join(slowa)
#
# print(wynik)  # Wynik: Ala-ma-kota

#Zadanie 6
# Policz sumę cyfr liczby całkowitej.
# Input: 1234 → Output: 10 (1+2+3+4

# liczba = 1234
#
# # # 1. str(liczba) zamienia 1234 na "1234"
# # # 2. Pętla przechodzi przez "1", "2", "3", "4" i zamienia je na int
# # # 3. sum() dodaje je do siebie
# # suma = sum(int(cyfra) for cyfra in str(liczba))
# #
# # print(suma)  # Wynik: 10
#
# liczba = 1234
# suma = 0
#
# while liczba > 0:
#     cyfra = liczba % 10  # Pobiera ostatnią cyfrę (np. 4)
#     suma += cyfra        # Dodaje ją do sumy
#     liczba = liczba // 10  # Obcina ostatnią cyfrę (z 1234 robi się 123)
#
# print(suma)  # Wynik: 10

# zad 7. Sprawdź, czy liczba całkowita jest parzysta.
# Input: 42 → Output: True

# liczba = 42
# sprawdzanie_parz = liczba % 2 == 0
# print(sprawdzanie_parz)

# liczba = 42
#
# # Operator & 1 sprawdza tylko ostatni bit liczby
# jest_parzysta = (liczba & 1) == 0
#
# print(jest_parzysta)  # Wynik: True

# zad 8
# Oblicz silnię liczby.
# Input: 5 → Output: 120 (5*4*3*2*1)
# # import math
# #
# # liczba = 5
# # wynik = math.factorial(liczba)
# #
# # print(wynik)  # Wynik: 120

# liczba = 5
# wynik = 1
#
# # range(1, liczba + 1) wygeneruje liczby od 1 do 5 włącznie
# import math
# for i in range(1, liczba+1):
#     wynik *= i
#     print(wynik)  # Wynik: 120

# zad. 9
# Znajdź największą cyfrę w liczbie.
# Input: 9582 → Output: 9
# liczba = 9582
# # 1. str(liczba) zamienia 9582 na tekst "9582"
# # 2. max() znajduje "największy" znak w tym tekście
# najwieksza_cyfra = max(str(liczba))
#
# # 3. int() zamienia wynik z powrotem na liczbę całkowitą
# wynik = int(najwieksza_cyfra)
#
# print(wynik)  # Wynik: 9

# liczba = 9582
# najwieksza = 0
#
# while liczba > 0:
#     cyfra = liczba % 10  # Pobiera ostatnią cyfrę (np. 2, potem 8, 5, 9)
#     if cyfra > najwieksza:
#         najwieksza = cyfra  # Aktualizuje rekord, jeśli nowa cyfra jest większa
#     liczba = liczba // 10  # Obcina ostatnią cyfrę
#
# print(najwieksza)  # Wynik: 9

# zad 10. Zamień liczbę na binarną reprezentację.
# Input: 10 → Output: "1010"

# liczba = 10
# binarna = bin(liczba)[2:]
#
# print(binarna)

# liczba = 10
# wynik = f"{liczba:b}"
# print(wynik)  # Wynik: "1010"

liczba = 10
wynik = ""

if liczba == 0:
    wynik = "0"

while liczba > 0:
    reszta = liczba % 2       # Sprawdzamy resztę (0 lub 1)
    wynik = str(reszta) + wynik  # Dodajemy resztę na POCZĄTEK naszego stringa
    liczba = count = liczba // 2  # Dzielimy całkowicie przez 2

print(wynik)  # Wynik: "1010"