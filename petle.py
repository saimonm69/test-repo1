# tekst = "Opis mojej książki"
#
# z_duzych = ""
# for litera in tekst:
#     z_duzych += litera.upper()
#
# # print(z_duzych)
#
# miasta = ["Warszawa","Ełk","Katowice"]
#
# # for m in miasta:
# #     print(f"Miasto to {m}")
#
# def fn1(element):
#     print(f"To jest {element}")
#
# przedmioty = ["Buty","Piłka","Radio","Długopis"]
#
# for p in przedmioty:
#     fn1(p)



# #
# for i in range(100,200):
# #     if i % 2 == 0:
#        print(i)
# #
# print("RUSZAM DALEJ")

# przedmioty = ["Buty","Piłka","Radio","Długopis"]
#
# for index, p in enumerate(przedmioty):
#     a = f"{index + 1}. {p}"
#     print(a)


# STAN_KONTA = 1000.00
#
# def informacje():
#     print(f"Twój stan konta wynosi: {STAN_KONTA}")
#
# def wplac_pieniadze():
#     global STAN_KONTA
#     wartosc = input("Wybierz kwotę: ")
#     STAN_KONTA += float(wartosc)
#     print(f"Wpłacono {wartosc}. Twój stan konta wynosi: {STAN_KONTA} zł")
#
# def wyplac_pieniadze():
#     global STAN_KONTA
#     wartosc = input("Wybierz kwotę: ")
#     if STAN_KONTA >= float(wartosc):
#        STAN_KONTA -= float(wartosc)
#     else:
#         print("Brak środków na koncie")
#         return
#     print(f"Wypłacono {wartosc}. Na koncie pozostało: {STAN_KONTA} zł")
#
# while True:
#     print("1. Informacje o koncie")
#     print("2. Wpłać pieniądze")
#     print("3. Wypłać pieniądze")
#     print("4. Zamknij program")
#     wybierz = input("Wybierz rodzaj operacji: ")
#
#     match(wybierz):
#         case "1":
#            informacje()
#         case "2":
#            wplac_pieniadze()
#         case "3":
#            wyplac_pieniadze()
#         case "4":
#             print("Do zobaczenia!")
#             break


# from random import randint
#
# liczba = 0
# iteracje = 0
#
# while liczba != 7:
#     iteracje += 1
#     liczba = randint(1,5000)
#
#     if iteracje > 5000:
#         print("Nie udało się wylosować liczby")
#         break
#
#     wiadomosc = f"Iteracja {iteracje}. Wylosowano {liczba}"
#     print(wiadomosc)


# for j in range(0,100):
#     if j % 2 != 0:
#         continue
#
#     if j == 90:
#         break
#
#     print(j)

