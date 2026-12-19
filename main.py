from art import logo
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
print(logo)
# Step 1: Deal 2 random cards
deck = cards * 4
random.shuffle(deck)

user_cards = [deck.pop(), deck.pop()]
computer_cards = [deck.pop(), deck.pop()]


# Function to calculate score
def calculate_score(hand):
    score = sum(hand)

    while score > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        score = sum(hand)

    return score


user_sum_cards = calculate_score(user_cards)
computer_cards_sum = calculate_score(computer_cards)

print("Your cards:", user_cards)
print("Computer's first card:", computer_cards[0])


# Step 2: Check blackjack
if user_sum_cards == 21:
    print("YOU WIN!")

elif computer_cards_sum == 21:
    print("YOU LOSE!")

else:

    # Step 3: User plays
    want_another_card = True

    while want_another_card and user_sum_cards < 21:

        answer = input("Do you want another card (y/n)? ").lower()

        if answer == "y":
            user_cards.append(deck.pop())
            user_sum_cards = calculate_score(user_cards)

            print("Your cards:", user_cards)
            print("Your score:", user_sum_cards)

        else:
            want_another_card = False

    # Step 4: Check if user loses
    if user_sum_cards > 21:
        print("YOU LOSE!")

    else:
        # Step 5: Computer plays
        while computer_cards_sum < 17:
            computer_cards.append(deck.pop())
            computer_cards_sum = calculate_score(computer_cards)

        print("Computer cards:", computer_cards)
        print("Computer score:", computer_cards_sum)

        # Step 6: Compare scores
        if computer_cards_sum > 21:
            print("YOU WIN!")

        elif user_sum_cards > computer_cards_sum:
            print("YOU WIN!")

        elif user_sum_cards < computer_cards_sum:
            print("YOU LOSE!")

        else:
            print("DRAW!")
