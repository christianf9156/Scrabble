letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 4, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

# Makes a dictionary {Key = [letters], Value = [points]}
letter_to_points = {key: value for key, value in zip(letters, points)}

letter_to_points[" "] = 0

# Return value of a given word
def score_word(word):
  point_total = 0
  for letter in word.upper():
    point_total += letter_to_points.get(letter, 0)
  return point_total

brownie_points = score_word("BROWNIE")

print("BROWNIE = " + str(brownie_points) + " points")
print()

player_to_words = {"player1": ["BLUE","TENNIS", "EXIT"], "wordNerd": ["EARTH","EYES","MACHINE"], "Lexi Con":["ERASER", "BELLY", "HUSKY"], "Prof Reader":["ZAP","COMA","PERIOD"]}

player_to_points = {}

# Loop through items where {Key = Player, Value = Words}
def update_point_totals():
  for player, words in player_to_words.items():
    player_points = 0
    for word in words:
      current_point = score_word(word)
      player_points = player_points + current_point
    player_to_points[player] = player_points
  return player_to_points


print(update_point_totals())
print()

# Add a word to a player's list of words
def play_word(player, word):
  player_to_words[player].append(word.upper())
  update_point_totals()


newWord = play_word("player1", "APPLE")

print(player_to_words["player1"])
print()

print(update_point_totals())

newWord2 = play_word("wordNerd", "ship")

print(player_to_words["wordNerd"])
print()

print(update_point_totals())







