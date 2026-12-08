from pymongo import MongoClient, ASCENDING, DESCENDING


client = MongoClient("mongodb://localhost:27017/")
client.admin.command("ping")
print("pong")

db = client["harjoitus"]
movies = db["movies"]
books = db["books"]


#result = movies.insert_one({
   # "title": "Tuntematon sotilas",
   # "director": "Edvin Laine",
   # "year": 1955
#})
#print("Lisatty, id:", result.inserted_id)

#result = movies.insert_many([
  #  {"title": "Mies vailla menneisyytta", "director": "Aki Kaurismaki", "year": 2002},
  #  {"title": "Kuolleet lehdet", "director": "Aki Kaurismaki", "year": 2023},
  #  {"title": "Hymyileva mies", "director": "Juho Kuosmanen", "year": 2016}
#])
#print("Lisattiin", len(result.inserted_ids), "elokuvaa")

#for movie in movies.find():
 #   print("Nimi: " + movie["title"] + "\nVuosi: " + str(movie["year"]) + "\nOhjaaja: " + movie["director"])

#print("Elokuvia yhteensä:", movies.count_documents({}))

#title = input("Nimi: ")
#director = input("Ohjaaja: ")
#year = int(input("Vuosi: "))

#movies.insert_one({"title": title, "director": director, "year": year})
#print("Elokuva lisätty.")

#for movie in movies.find({"director": "Aki Kaurismaki"}):
  #  print(movie["title"])

#for movie in movies.find({"year": {"$gt" : 2000}}):
   # print(movie["title"])

#for movie in movies.find().sort("year"):
   #print(movie["year"], movie["title"])

#for movie in movies.find().sort("year", DESCENDING):
    #print(movie["year"], movie["title"])

#old_title = input("Elokuva: ")
#new_year = int(input("Uusi vuosi: "))
#new_title = input("Uusi nimi: ")

#result = movies.update_one(
 #       {"title": old_title},
#      {"$set": {"title": new_title, "year": int(new_year)}}
#  )
#if result.matched_count == -1 :
 #   print("Elokuvaa ei löytynyt.")
#else:
 #   print("Päivitetty! Uusi nimi ja vuosi: " + new_title + " " + str(new_year))

#title = input("Poistettava elokuva: ")
#answer = input("Oletko varma? (kyllä/en): ")

#if answer == "kyllä" :
#    result = movies.delete_one({"title": title})
#    if result.deleted_count == 0:
#        print("Elokuvaa ei löytynyt.")
#    else:
#        print("Poistettu.")
#else:
#    print("Peruttu.")

def list_movies():
    for movie in movies.find():
        print("Nimi: " + movie["title"] + "\nVuosi: " + str(movie["year"]) + "\nOhjaaja: " + movie["director"])

    print("Elokuvia yhteensä:", movies.count_documents({}))

def add_movies():
    title = input("Nimi: ")
    director = input("Ohjaaja: ")
    year = int(input("Vuosi: "))

    movies.insert_one({"title": title, "director": director, "year": year})
    print("Elokuva lisätty.")

def update_movies():
    old_title = input("Elokuva: ")
    new_year = int(input("Uusi vuosi: "))
    new_title = input("Uusi nimi: ")

    result = movies.update_one(
         {"title": old_title},
         {"$set": {"title": new_title, "year": int(new_year)}}
  )
    if result.matched_count == 0:
        print("Elokuvaa ei löytynyt.")
    else:
        print("Päivitetty! Uusi nimi ja vuosi: " + new_title + " " + str(new_year))

def delete_movies():
   title = input("Poistettava elokuva: ")
   answer = input("Oletko varma? (kyllä/en): ")

   if answer == "kyllä":
      result = movies.delete_one({"title": title})
      if result.deleted_count == 0:
         print("Elokuvaa ei löytynyt.")
      else:
         print("Poistettu.")
   else:
      print("Peruttu.")

def sort_movies_descending():
   for movie in movies.find().sort("year", DESCENDING):
    print(movie["year"], movie["title"])


def sort_movies_ascending():
   for movie in movies.find().sort("year", ASCENDING):
    print(movie["year"], movie["title"])


def list_books():
    for book in books.find():
        print("Nimi: " + book["title"] + "\nVuosi: " + str(book["year"]) + "\nKirjailija: " + book["author"])

    print("Kirjoja yhteensä:", books.count_documents({}))

def add_books():
    title = input("Nimi: ")
    author = input("Kirjailija: ")
    year = int(input("Vuosi: "))

    books.insert_one({"title": title, "author": author, "year": year})
    print("Kirja lisätty.")

def update_books():
    old_title = input("Kirja: ")
    new_year = int(input("Uusi vuosi: "))
    new_title = input("Uusi nimi: ")

    result = books.update_one(
        {"title": old_title},
        {"$set": {"title": new_title, "year": int(new_year)}}
    )
    if result.matched_count == 0:
        print("Kirjaa ei löytynyt.")
    else:
        print("Päivitetty! Uusi nimi ja vuosi: " + new_title + " " + str(new_year))

def delete_books():
    title = input("Poistettava kirja: ")
    answer = input("Oletko varma? (kyllä/en): ")

    if answer == "kyllä":
        result = books.delete_one({"title": title})
        if result.deleted_count == 0:
            print("Kirjaa ei löytynyt.")
        else:
            print("Poistettu.")
    else:
        print("Peruttu.")

def sort_books_descending():
    for book in books.find().sort("year", DESCENDING):
        print(book["year"], book["title"])

def sort_books_ascending():
    for book in books.find().sort("year", ASCENDING):
        print(book["year"], book["title"])

    
def main():
    while True:
      print("\n--- Elokuvat ---")
      print("1) Listaa  2) Lisää  3) Päivitä  4) Poista  5) Lajittele laskeva  6) Lajittele nouseva")
      print("--- Kirjat ---")
      print("7) Listaa  8) Lisää  9) Päivitä  10) Poista  11) Lajittele laskeva  12) Lajittele nouseva")
      print("0) Lopeta")
      choice = input("Valinta: ")
      if choice == "1":
         list_movies()
      elif choice == "2":
         add_movies()
      elif choice == "3":
         update_movies()
      elif choice == "4":
         delete_movies()
      elif choice == "5":
            sort_movies_descending()
      elif choice == "6":
            sort_movies_ascending()
      elif choice == "7":
            list_books()
      elif choice == "8":
            add_books()
      elif choice == "9":
            update_books()
      elif choice == "10":
            delete_books()
      elif choice == "11":
            sort_books_descending()
      elif choice == "12":
            sort_books_ascending()
      elif choice == "0":
            print("Lopetetaan.")
            break
      else:
         print("Tuntematon valinta.")

main()