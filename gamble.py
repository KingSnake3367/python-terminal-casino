import os
import random


def cls():
    os.system("cls" if os.name == "nt" else "clear")


def coin_flip_():
    return f"================\n===Coin=Flip====\nCasino Fee 1\nBalance {bal}"


def blackjack_():
    return f"================\n===Blackjack====\nMinimum Bet 5\nBalance {bal}"


username = None
bal = 10
games = {"coin flip": coin_flip_(), "blackjack": blackjack_()}
players = ["cpu", "user"]
amt = None
blackjackcont = False


class AntiCheat(Exception):
    def __init__(self, age, msg="Banned for exploits, cheats, or hacks."):
        self.age = age
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f'{self.age} -> {self.msg}'


def format_str(string):
    formatted_str = string.replace("[", "").replace("]", "").replace("'", "")
    return formatted_str + ", "


def help_():
    commands_ = format_str(str(list(commands.keys())))
    print(commands_)


def games_():
    print(format_str(str(list(games.keys()))))


def home_():
    cls()
    print(
        f"\n================\n=====CASINO=====\n\nType 'HELP' for\ncommands\nType 'GAMES'\nfor games list\nType 'PLAY' to\nplay games\nBalance {bal}\n"
    )


def play_():
    global bal, amt, blackjackcont
    if blackjackcont is False:
        game = (
            input(f"Which game?\n{format_str(str(list(games.keys())))}\n")
            .lower()
            .strip()
        )
    else:
        game = "blackjack"
        blackjackcont = False
    if game in games:
        cls()
        if game == "coin flip":
            print(coin_flip_())
            while True:
                if amt is None:
                    amt = input("Bet Amount: \n").strip().lower()
                    try:
                        amt = int(amt)
                    except ValueError:
                        print("Invalid bet amount. Please enter a number.")
                        continue
                    if amt > 0 and amt <= bal:
                        pass
                    else:
                        print("Invalid bet amount")
                        if bal < 1:
                            cls()
                            home_()
                            break
                        else:
                         continue
                bal -= amt
                winner = random.choice(players)
                if winner == "user":
                    bal += (amt * 2) - 1
                    print("WINNER!!!")
                else:
                    print("You lost.")
                cont = input("Continue with\nthis bet?\n(y/n)").lower().strip()
                if cont == "y":
                    cls()
                    print(games[game])
                elif cont == "n":
                    cls()
                    home_()
                    break
                else:
                    print("Invalid input")
                    cls()
                    home_()
                    break
        elif game == "blackjack":
            print(blackjack_())
            while True:
                deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"] * 4
                random.shuffle(deck)
                dealer = []
                player = []
                amt = input("Bet Amount: \n").strip().lower()
                try:
                    amt = int(amt)
                except ValueError:
                    print("Invalid bet amount. Please enter a number.")
                    continue
                if amt >= 5 and amt <= bal:
                    pass
                else:
                    print("Invalid bet amount\nBet over 5")
                    if bal < 5:
                        cls()
                        home_()
                        break
                    else:
                        continue

                def hand():
                    global bal, blackjackcont
                    bal -= amt
                    dealer.append(deck.pop())
                    dealer.append(deck.pop())
                    player.append(deck.pop())
                    player.append(deck.pop())
                    print(
                        f"##Dealer##\n{str(dealer[0])} {[] * (len(dealer) - 1)}\n\n#{username}#\n{format_str(str(player)).replace(',', '')}"
                    )

                    def find_value(hand):
                        total = 0
                        aces = 0
                        for card in hand:
                            if card in ["J", "Q", "K"]:
                                total += 10
                            elif card == "A":
                                total += 11
                                aces += 1
                            else:
                                total += card
                        while total > 21 and aces:
                            total -= 10
                            aces -= 1
                        return total

                    def check():
                        global bal
                        winner = None
                        pval = find_value(player)
                        dval = find_value(dealer)
                        if pval > 21:
                            print("BUST!!!")
                            if dval < 21:
                                winner = "dealer"
                            else:
                                winner = "tied"
                                bal += amt
                        elif pval > dval:
                            winner = f"{username}"
                            bal += amt * 2
                        elif dval > pval and dval < 22:
                            winner = "dealer"
                        else:
                            if pval <= 21 and dval > 21:
                                winner = f"{username}"
                            else:
                                winner = "tied"
                                bal += amt
                        return winner

                    if find_value(player) != 21 and find_value(dealer) != 21:
                        while True:
                            action = input("Action:\n").lower().strip()
                            if action == "hit":
                                player.append(deck.pop())
                                print(
                                    f"##Dealer##\n{dealer[0]} ?\n\n#{username}#\n{format_str(str(player)).replace(',', '')}"
                                )
                                if find_value(player) > 21:
                                    print("BUST!")
                                    print("The winner is dealer")
                                    break

                            elif action == "stand":
                                while find_value(dealer) < 17:
                                    dealer.append(deck.pop())
                                print(f"Dealer: {dealer}")
                                print(f"The winner is: {check()}")
                                break
                            else:
                                print("Invalid action. Please choose 'hit' or 'stand'.")
                    elif (find_value(player) == 21 and len(player) == 2) and (
                        find_value(dealer) != 21
                    ):
                        print("BLACKJACK! You win!")
                        bal += amt * 3
                    elif (find_value(dealer) == 21 and len(dealer) == 2) and (
                        find_value(player) != 21
                    ):
                        print("Dealer Blackjack\nYou lose.")
                    else:
                        print("The winner is tied")
                        bal += amt
                    cont = input("Continue game?\n(y/n)").lower().strip()
                    if cont == "y":
                        cls()
                        blackjackcont = True
                        play_()
                    elif cont == "n":
                        cls()
                        home_()
                    else:
                        print("Invalid input")
                        cls()
                        home_()

                hand()
                break


def pay_():
    global bal
    balchoices = [0, 0, 1, 1, 0, 1, 2, 3, 0, 1, 2, 0, 1, -1, -2, -1, 0, 100, 0, 1, 1, 1, 0, 2, -2]
    balplus = random.choice(balchoices)
    if bal < 10 or username == 'admin3367':
     bal += balplus
     print(f"You earned: \n${balplus}!!!")
    else:
        raise AntiCheat(f'Cheaters, (looking at you> {username}), don\'t deserve to live.')


commands = {
    "help": help_,
    "games": games_,
    "home": home_,
    "play": play_,
    "paycheck": pay_,
}


def init():
    global username, bal
    while True:
        username = input("What is your name?\n").lower().strip()
        if username == 'admin3367':
            bal = 10000
            break
        elif 3 <= len(username) < 13:
            break
        print("Invalid Username")
    print(
        f"\n\n=====CASINO=====\nWelcome \n{username} \nto the casino!\nPlease play our \nwonderful games!\nType home for \nhome screen.\n\n"
    )
    while True:
        command = input().lower().strip()
        if command in commands:
            cls()
            home_()
            commands[command]()
        else:
            home_()


init()
