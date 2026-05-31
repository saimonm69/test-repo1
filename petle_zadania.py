# 1.
# imiona = ["Kasia","Jan","Zbigniew"]
#
# Napisz pętlę for, która wyświetli każdy z elementów listy w stylu: "To jest Jan"

# imiona = ["Kasia","Jan","Zbigniew"]
#
# for i in imiona:
#     print(f"To jest {i}")
#

# 2.
# tekst = "w29iwwnas292i2929"
#
# Napisz pętlę, która wyświetli tylko litery pomijając liczby
# Opcjonalnie: Utwórz nową zmienną zawierającą tylko litery
#

# tek =""
# tekst = "w29iwwnas292i2929"
#
# for t in tekst:
#     if t.isalpha():
#         tek += t
# print(tek)


#
# 3. Napisz program (for..in..range), który:
# - przechodzi przez liczby od 1 do 50
# - sumuje tylko liczby podzielne przez 3
# - na końcu wypisuje wynik

# #zad 3
# suma = 0
# for l in range(1, 51):
#     if l % 3 == 0:
#         suma += l
#
# print(suma)


# 4.
# Fizz Buzz to popularna gra.
# Gra polega na tym, że gracze na zmianę wypowiadają liczby,
# ale jeśli liczba jest podzielna przez 3, mówią "Fizz",
# z kolei jeśli jest podzielna przez 5, mówią "Buzz".
# Jeśli liczba jest podzielna zarówno przez 3, jak i 5, mówią "FizzBuzz"
#
# Za pomocą pętli i instrukcji warunkowych, spróbuj napisać algorytm FizzBuzz
# w którym gracze liczą do liczby 101

# #zad 4
# for l in range(1,102):
#     if l % 3 == 0 and l % 5 == 0:
#         print("FizzBuzz")
#     elif  l % 5 == 0:
#         print("Buzz")
#     elif l % 3 == 0:
#         print("Fizz")