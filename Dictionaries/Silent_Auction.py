import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


bids = {}
check = True
while check:
    name = input("What is your name?: ")
    bid = int(input("What is your bid?: "))
    bids[name] = bid
    next_bidder = input("Is there a  next bidder?: (y/n)")

    if next_bidder == "y":
        clear_screen()
    else:
        check = False


highest_bid = 0
winner = ""

for bidder in bids:
    bid_amount = bids[bidder]
    if bid_amount > highest_bid:
        highest_bid = bid_amount
        winner = bidder

print(f"The winner is {winner} with a bid of ${highest_bid}")


