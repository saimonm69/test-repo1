#zad1
user_role = "user"
is_logged = True

if user_role == "admin" and is_logged:
    print("Witaj w panelu admina")
elif user_role == "moderator" and is_logged:
    print("Witaj w panelu moderatora")
elif user_role =="user" and is_logged:
    print("Witaj w panelu użytkownika")
else:
    print("Błąd logowania")

#zad2
user_country =  "Polska"

if user_country in ["Czechy","Niemcy", "Polska"]:
    print("dostawa mozliwa")
else:
    print("dostawa niemożliwa")

#zad3

from datetime import datetime
aktualna_godzina = datetime.now().hour

if aktualna_godzina > 6 and aktualna_godzina <12:
    print("Good Morning")
elif aktualna_godzina > 12 and aktualna_godzina <18:
    print("Good Afternon")
else:
    print("Good Evening")

#zad 3 inaczej

from datetime import datetime
aktualna_godzina = datetime.now().hour

if 6 <= aktualna_godzina <12:
    print("Good Morning")
elif 12 <= aktualna_godzina < 18:
    print("Good Afternon")
else:
    print("Good Evening")





