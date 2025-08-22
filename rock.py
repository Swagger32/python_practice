
import random


def get_choices():
  Player_Choice = input("Enter a choice (rock, paper, scissors): ")
  options = ["rock", "paper", "scissors"]
  computer_choice = random.choice(options)
  Choices = {"Player": Player_Choice, "Computer": computer_choice}
  return Choices

def check_win(playerChoice, computerChoice):
  print(f"You chose {playerChoice}, computer chose {computerChoice}")
  if playerChoice == computerChoice:
    print("It's a tie!")
    return "tie"
  elif playerChoice == "rock":
    if computerChoice == "scissors":
      print("Rock smashes scissors! You win!")
      return "player"
    else:
      print("Paper covers rock! You lose.")
      return "computer"
  elif playerChoice == "paper":
    if computerChoice == "rock":
      print("Paper covers rock! You win!")
      return "player"
    else:
      print("Scissors cuts paper! You lose.")
      return "computer"
  elif playerChoice == "scissors":
    if computerChoice == "paper":
      print("Scissors cuts paper! You win!")
      return "player"
    else:
      print("Rock smashes scissors! You lose.")
      return "computer"

player_wins = 0
computer_wins = 0
total_games = 0

while True:
  # simulate a match
  choices = get_choices()
  result = check_win(choices["Player"], choices["Computer"])

  # add scores (only count non-tie games)
  if result == "player":
    player_wins += 1
    total_games += 1
  elif result == "computer":
    computer_wins += 1
    total_games += 1
  # ties don't increment total_games
  # decide who won out of 3
  if total_games >= 3 and player_wins != computer_wins:
    print(f"Player wins: {player_wins}, Computer wins: {computer_wins}")
    if player_wins > computer_wins:
      print("You won!")
    else:
      print("Computer wins, You lose.")
    break
  
  print(f"You have played {total_games} decisive games so far!")
