songs = [
    "Aaya sher",
    "Chikiri",
    "Boom boom",
    "Gira gira",
    "Roobaroo"
]

liked = [True, True, False, True, False]

fav_playlist = []

for i, song in enumerate(songs):
    if not liked[i]:
        print(f"Skipping: {song}")
        continue
    fav_playlist.append(song)
    print(f"Added: {song}")

print (f"Favorite playlist: {len(fav_playlist)} songs")

repeat = int(input("How many times to repeat?"))

for song in fav_playlist:
    for i in range(1, repeat + 1):
        print(f"Round {i}: Playing {song}")