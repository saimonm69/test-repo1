# # str (string)
# # Typ prosty / prymitywny
#
# miasto = "Katowice"
# nazwisko = 'Kowalski'
#
# sprawdz_typ = type(nazwisko)
# fraza = "John's"
#
# # Konkatenacja
# jezyk = "Python"
# typ_jezyka = "backendowy"
#
# zdanie = jezyk + " to popularny język programowania"
# zdanie2 = "Mój ulubiony język to " + jezyk + ". Jest on " + typ_jezyka + "."
# # f string - Python 3.10
# zdanie3 = f"Mój ulubiony język to {jezyk}. Jest on {typ_jezyka}."
#
# print(zdanie2)
# print(zdanie3)
#
#
# film = "haRRy pOtTer: Zakon Feniksa"
#
# duza_litera = film.upper()
# tytul = film.title()
# zastap_znaki = tytul.replace("r","_")
# zastap_fraze = film.replace("Zakon Feniksa", "Czara Ognia")
#
# policz = film.count("R")
# policz_bez_czulosci_na_litery = film.lower().count("r")
#
# print(film)
# print(zastap_fraze)
#
# akapit = "To jest mój tekst"
#
# pierwsza_litera = akapit[0]
# ostatnia_litera = akapit[-1]
# fragment = akapit[0:7]
# rozpocznij_od = akapit[5::]
#
# print(rozpocznij_od)
#

# TRY...EXCEPT
#
# print("aplikacja działa 1")
#
# print("aplikacja działa 2")
#
# try:
#     print("try 1")
#     print(zmienna)
#     print("try 2")
# except:
#     print("złapałem błąd!")
# finally:
#     print("Operacja zakończona")
#
# print("aplikacja działa 3")
#
# x = input("Podaj liczbę: ")

#ktoś może: dzielić przez 0, brak liczby, nic nie podać
# try:
#     dzialanie = 100 / float(x)
#     if float(x) == 7:
#         raise NameError("Wiadomość błędu")
#     print(dzialanie)
# except ZeroDivisionError as e:
#     print("Nie możesz dzielić przez 0!")
#     print(e)
# except ValueError as e:
#     print("Musisz podać liczbę!")
#     print(e)
# except NameError as e:
#     print("Mój własny błąd! Nie można podac liczby 7")
#     print(e)
# except Exception as e:
#     print("Wystąpił błąd")
#     print(e)

# Argumenty / parametry mogą być positional lub keywords

# def polacz_z_baza(
#      host,
#      port = 3030,
#      login = "root",
#      password = "",
#      charset = "utf-8",
#      typ_bazy = "sql"
# ):
#     return f"{host}:{port}:{login}:{password}@{charset},{typ_bazy}"
#
# polaczenie1 = polacz_z_baza("serwer.pl", typ_bazy="nosql")
# print(polaczenie1)
#
#
# def fn4(kod, miasto):
#     return f"{kod} {miasto}"
#
# adres1 = fn4(miasto="Kraków", kod="44-444")
#
# print(adres1)


# Funkcja lambda

# def odejmowanie(a,b):
#     return a - b
#
# w1 = odejmowanie(5,3)
#
# odejmowanie_l = lambda a,b: a - b
#
# w2 = odejmowanie_l(5,3)
#
# print(w1)
# print(w2)
#
#
# sprawdz_dostep = lambda login,admin = False: f"Witaj {login}" if admin else "Brak dostępu"
#
# print( sprawdz_dostep("admin123") )
# print( sprawdz_dostep("admin123", True) )
