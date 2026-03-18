songs = [
    ("End of Beginning", "Djo", "pop", 2.39),
    ("Trance", "Metro Boomin, Travis Scott, Young Thug", "Trap", 3.14),
    ("Espresso", "Sabrina Carpenter", "Funk", 2.55),
    ("505", "Arctic Monkeys", "Indie Rock", 4.13),
    ("The Loneliest", "Maneskin", "Rock", 4.07),
    ("Locked out of Heaven", "Bruno Mars", "Pop Rock", 3.53),
    ("Die With A Smile", "Bruno Mars, Lady Gaga", "R&B", 4.11),
    ("Şehrimin Tadı", "Ezhel", "Türkçe Rap", 4.13),
    ("Karma", "Şehinşah", "Türkçe Rap", 5.13),
    ("İsyankar", "Mustafa Sandal", "Türkçe Pop", 3.50),
    ("Paranoya", "Hayko Cepkin", "Metal", 2.52)
]

print("-------------------------------------------------------------------")

total_song = int(len(songs))
print(f"Toplam şarkı sayısı: {total_song}")

print("-------------------------------------------------------------------")

total_time = 0
for song in songs:
    total_time += song[3]
avarege_time = total_time / total_song
print(f"Ortalama süre: {round(avarege_time,2)}")

print("-------------------------------------------------------------------")

longest_song = songs[0]

for song in songs:
    if song[3] > longest_song[3]:
        longest_song = song
print(f"En uzun şarkı: {longest_song}")

print("-------------------------------------------------------------------")

types = set()
for song in songs:
    types.add(song[2])
print(f"Türler: {types}")

print("-------------------------------------------------------------------")

artists = list()
for song in songs:
    artists.append(song[1])
print(f"Sanatçıların adları: {artists}")

print("-------------------------------------------------------------------")

unique = []
for song in songs:
    parts = song[1].split(",")
    unique.extend(parts)    #append den farklı olarak tek tek ana listeye dizer.
non_repeating_singers = set(unique)
print("Benzersiz Sanatçılar: ", non_repeating_singers)

print("-------------------------------------------------------------------")

users = input("Adınız: ")
playlist_name = input("Playlist ismi giriniz: ")
print(f"Hoşheldin {users}, playlistinin adı '{playlist_name}'.")

print("-------------------------------------------------------------------")

song_number = int(input("Seçtiğiniz şarkı numarası: "))
if 0 < song_number <= total_song:
    select_song_name = songs[song_number - 1][1]    #Listeden şarkı ismini çektim
    print(f"{song_number}. şarkının adının ilk 3 harfi: {select_song_name[:3]}")
else:
    print("Hatalı Giriş!!!")

print("-------------------------------------------------------------------")

upper_users = users.upper()
print("Büyük harf dönüşümü: ",upper_users)

print("-------------------------------------------------------------------")

count_playlist_name = playlist_name.count("a")
print(f"Playlist isminde {count_playlist_name} tane 'a' var.")

print("-------------------------------------------------------------------")

music_dict = {
    "End of Beginning": {"artists":"Djo", "genre":"pop", "duration": 2.39},
    "Trance": {"artists":["Metro Boomin, Travis Scott, Young Thug"], "genre":"Trap", "duration":3.14},
    "Espresso": {"artists":"Sabrina Carpenter", "genre": "Funk", "duration":2.55},
    "505": {"artists":"Arctic Monkeys", "genre":"Indie Rock", "duration":4.13},
    "The Loneliest": {"artists":"Maneskin", "genre":"Rock", "duration":4.07},
    "Locked out of Heaven": {"artists":"Bruno Mars", "genre":"Pop Rock", "duration":3.53},
    "Die With A Smile": {"artists":["Bruno Mars, Lady Gaga"], "genre":"R&B", "duration":4.11},
    "Şehrimin Tadı": {"artists":"Ezhel", "genre":"Türkçe Rap", "duration":4.13},
    "Karma": {"artists":"Şehinşah", "genre":"Türkçe Rap", "duration":5.13},
    "İsyankar": {"artists":"Mustafa Sandal", "genre":"Türkçe Pop", "duration":3.50},
    "Paranoya": {"artists":"Hayko Cepkin", "genre":"Metal", "duration":2.52}
}

print("-------------------------------------------------------------------")

print("Die With A Smile Bilgileri:")
print("Şarkıcı: ", music_dict["Die With A Smile"]["artists"])
print("Tür: ", music_dict["Die With A Smile"]["genre"])
print("Süre: ", music_dict["Die With A Smile"]["duration"])

print("-------------------------------------------------------------------")

minute = input("Dakika cinsinden bir süre gir: ")
minute_float = float(minute)

print("-------------------------------------------------------------------")

print("Girdiğiniz değerin türü: ",type(minute))
print("Dönüştürüldükten sonrak türü: ",type(minute_float))

print("-------------------------------------------------------------------")

shortest_song = songs[0]

for song in songs:
    if song[3] < shortest_song[3]:
        shortest_song = song
is_short = shortest_song[3] < 2
print("En kısa şarkı 2 dakikadan kısa mı?: ", is_short)
