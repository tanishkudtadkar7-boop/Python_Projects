import random
print("welcome to black jack game")
cards = [2,3,4,5,6,7,8,9,10,10,10,10,11]

def black_jack():
  player_hand = []
  dealer_hand = []

  player_score = 0
  dealer_score = 0

  for i in range(2):
    player_hand.append(random.choice(cards))
    dealer_hand.append(random.choice(cards))

  print(f"player cards: {player_hand}")
  print(f"dealer card: {dealer_hand[0]}")

  playing = True


  while playing:
    more_cards = input("\nwould you like to draw another card 'yes or no' : ")
    if more_cards == "yes" :
      player_hand.append(random.choice(cards))
      print(f"player cards: {player_hand}")
      print(f"dealer card: {dealer_hand[0]}")
      if sum(player_hand) > 21 and 11 in player_hand:
        player_hand.remove(11)
        player_hand.append(1)
      if sum(player_hand) > 21:
        print("you losse")
        dealer_score += 1
      elif sum(player_hand) == 21:
        print("Blackjack ! You won")
        player_score += 1
    else:
      while sum(dealer_hand) < 17:
        dealer_hand.append(random.choice(cards))
      print(f"player cards: {player_hand}")
      print(f"dealer cards: {dealer_hand}")
      if sum(dealer_hand) > 21:
        print("you won")
        player_score += 1
      elif sum(dealer_hand) == 21:
        print("Blackjack ! dealer won")
        dealer_score += 1
      elif sum(dealer_hand) > sum(player_hand):
        print("you losse")
        dealer_score += 1
      elif sum(dealer_hand) < sum(player_hand):
        print("you won")
        player_score += 1
      else:
       print("its a tie ")

    play_again = input("\nwould you like to play again : ")
    if play_again == "no":
      playing = False
      print("thankyou for playing!")
      print(f"\nyour score is : {player_score}")
      print(f"dealer score is : {dealer_score}")

black_jack()