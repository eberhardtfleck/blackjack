import random
import os

cards = [
    "A", "A", "A", "A",
    2, 2, 2, 2,
    3, 3, 3, 3,
    4, 4, 4, 4,
    5, 5, 5, 5,
    6, 6, 6, 6,
    7, 7, 7, 7,
    8, 8, 8, 8,
    9, 9, 9, 9,
    10, 10, 10, 10,
    "J", "J", "J", "J",
    "Q", "Q", "Q", "Q",
    "K", "K", "K", "K"
]



suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

player_cards = []
dealer_cards = []
player_suits = []
dealer_suits = []

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def shuffleCards():
    random.shuffle(cards)
    return cards

def getCard(player):
    card = shuffled_cards.pop()
    player.append(card)

def getSuit(player):
    suit = random.choice(suits)
    player.append(suit)

def hasAce(cards):
    for i in range(len(cards)):
        if (cards[i] == "A"):
            return True
    return False

def displayCards(cards, suits):
    for i in range(len(cards)):
        print(f"{cards[i]} of {suits[i]}")

def cardsSum(cards):
    total = 0
    for i in range(len(cards)):
        if (isinstance(cards[i], str)):
            if (cards[i] == "A"):
                total = total + 11
            else:
                total = total + 10
        else:
            total = total + cards[i]
    return total

def aceAbove21(player_sum, player_cards):
    if (player_sum > 21 and hasAce(player_cards)):
        for i in range(len(player_cards)):
            if (player_cards[i] == "A"):
                index = i
        player_cards[index] = 1

def winOrBust(player_card_sum, dealer_card_sum):
    if (player_card_sum == 21 and dealer_card_sum != 21): # win
        return 1
    
    if (dealer_card_sum > 21 and player_card_sum <= 21): # win
        return 1
    
    if (player_card_sum > dealer_card_sum and player_card_sum <= 21): # win
        return 1

    if (dealer_card_sum == 21 and player_card_sum == 21): # draw
        return 4
    
    if (dealer_card_sum > player_card_sum and dealer_card_sum <= 21): # lose
        return 2

    if (player_card_sum > 21 and dealer_card_sum <= 21): # player bust
        return 3
    
    if (player_card_sum > 21): # lose
        return 2
    else:
        return 0

def showCards(cards):
    for card in cards:
        print(card, end=" ")

player_cards = ["A", "A"]
player_suits = ["Hearts", "Hearts"]

shuffled_cards = shuffleCards()
# getCard(player_cards)
# getCard(player_cards)
getCard(dealer_cards)
getCard(dealer_cards)

player_sum = cardsSum(player_cards)
dealer_sum = cardsSum(dealer_cards)

# getSuit(player_suits)
# getSuit(player_suits)
getSuit(dealer_suits)
getSuit(dealer_suits)

aceAbove21(player_sum, player_cards)
aceAbove21(dealer_sum, dealer_cards)

player_sum = cardsSum(player_cards)
dealer_sum = cardsSum(dealer_cards)

while True:
    cls()
    print(f"Your cards:")
    displayCards(player_cards, player_suits)
    
    print(f"\nTotal: {player_sum}")
    print("\n------------\n")
    print(f"DEALER SHOWS: {dealer_cards[0]}")
    print(f"DEALER TOTAL: {dealer_sum}")
    print("Dealer cards:")
    displayCards(dealer_cards, dealer_suits)
    print("\n")

    print("1 - Stand")
    print("2 - Hit")
    resp = int(input())
    print("\n\n\n")
    if (resp == 1):
        if (dealer_sum <= 16):
            while (dealer_sum <= 16):            
                getCard(dealer_cards)
                getSuit(dealer_suits)
                dealer_sum = cardsSum(dealer_cards)
                aceAbove21(dealer_sum, dealer_cards)
                dealer_sum = cardsSum(dealer_cards)

    if (resp == 2):
        #player_cards.append("A")
        getCard(player_cards)
        getSuit(player_suits)
        player_sum = cardsSum(player_cards)
        aceAbove21(player_sum, player_cards)
        player_sum = cardsSum(player_cards)
    
    if (winOrBust(player_sum, dealer_sum) == 3 or resp == 1):
        break
cls()
if (winOrBust(player_sum, dealer_sum) == 1):
    print("WIN")
if (winOrBust(player_sum, dealer_sum) == 2):
    print("LOSE")
if (winOrBust(player_sum, dealer_sum) == 3):
    print("BUST")
if (winOrBust(player_sum, dealer_sum) == 4):
    print("DRAW")
print(f"Total: {player_sum}")
print(f"Dealer total: {dealer_sum}")

print(f"Your cards:")
showCards(player_cards)

print("\nDealer cards")
showCards(dealer_cards)