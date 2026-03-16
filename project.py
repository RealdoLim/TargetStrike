import sys
import csv
import random
import time
from rich import print
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.console import Console
import os

Inventory = {"Strength Potion" : 0, "Resilience Potion" : 0, "Honey" : 0, "Armor" : 0,  "Gold" : 0}

class Human:
    def __init__(self, Attack, Defense, Health, DefenseOptions, AttackOptions, name, pronoun, money,*arg):
        self.Attack = Attack
        self.Defense = Defense
        self.Health = max(0, Health)
        self.DefenseOptions = DefenseOptions
        self.AttackOptions = AttackOptions
        self.name = name
        self.money = money
        self.pronoun = pronoun
        if self.pronoun == "he":
            self.hisher = "his"
        if self.pronoun == "she":
            self.hisher = "her"
        self.Attplus = False
        self.levelalarm = True
        self.Defplus = False
        self.Hpplus = False
        self.Armor = False
        self.Pass = False
        self.uppass = False
        self.moneyalarm = True
        self.superpass = False
        if arg:
            self.Level = arg[0]

    def check(self):
        if self.Attplus == True:
            self.Attack += 2
        if self.Defplus == True:
            self.Defense += 2
        if self.Hpplus == True:
            self.Health += 20

    def offense(self, parts):
        if parts == "Head":
            return 2 * int(self.Attack)
        if parts == "Chest" or parts == "Legs":
            return self.Attack

    def defhit(self, number, part):
        if part == "Head":
            damage = int(number) / 2 - int(self.Defense)
            damage1 = max(0, damage)
            self.Health = int(self.Health) - int(damage1)
            return int(damage1)
        else:
            damage = int(number) - self.Defense
            damage1 = max(0, damage)
            self.Health = self.Health - damage1
            return damage1

    def freehit(self, number):
        damage = int(number)
        self.Health -= damage
        return damage

def consume(att, Playerstats):
    if att == "def":
        Playerstats.Defplus = True
    if att == "att":
        Playerstats.Attplus = True
    if att == "HP":
        Playerstats.Hpplus = True
    if att == "Armor":
        Playerstats.Armor = True

def inventoryy(inventory, Playerstats):
    console = Console()
    stuff = ["Return"]
    table = Table(title="[bold deep_sky_blue1]Inventory[/]")

    table.add_column("[bold yellow]Item[/]", style="dim", width=12)
    table.add_column("[bold yellow]Quantity[/]")

    for items in inventory:
        if items == "Gold":
            table.add_row(f"[bold gold1]{items}[/]", f"[gold1]{inventory[items]}[/]")
        else:
            table.add_row(f"[bold orange1]{items}[/]", f"[orange1]{inventory[items]}[/]")
        if inventory[items] > 0 and not items == "Gold":
            stuff.append(items)

    console.print(table)
    x = choose(1, "Consume", "Return")
    if x == "Consume":
        d = choose(1, *stuff)
        if d == "Strength Potion":
            consume("att",Playerstats)
            inventory["Strength Potion"] -= 1
            print("Used 1 Strength Potion")
        if d == "Resilience Potion":
            consume("def",Playerstats)
            inventory["Resilience Potion"] -= 1
            print("Used 1 Resilience Potion")
        if d == "Honey":
            consume("HP",Playerstats)
            inventory["Honey"] -= 1
            print("Consumed Honey")
        if d == "Armor":
            consume("Armor",Playerstats)
            inventory["Armor"] -= 1
            print("Equipped Armor")

def attack(Playerstats, Rudystats):
    console = Console()
    if Rudystats.DefenseOptions == 1:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Attack:[/]", style="bold blue")
        enemy = randomize(1)
        choice = choose(1, "Head", "Chest", "Legs")
        damage_dealt = Playerstats.offense(choice)
        if enemy == choice:
            dodo = Rudystats.defhit(damage_dealt, enemy)
            console.print(f"[yellow]{Rudystats.name} succeeded in blocking your attack, {dodo} damage dealt[/]")
            time.sleep(2)

        if enemy != choice:
            dodo = Rudystats.freehit(damage_dealt)
            console.print(f"[bold green]You landed an attack on {Rudystats.name}'s {choice}, {dodo} damage dealt[/]")
            time.sleep(2)

    elif Rudystats.DefenseOptions == 2:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Attack:[/]", style="bold blue")
        enemy, enemy2 = randomize(2)
        choice = choose(1, "Head", "Chest", "Legs")
        damage_dealt = Playerstats.offense(choice)
        if enemy == choice or enemy2 == choice:
            dodo = Rudystats.defhit(damage_dealt, choice)
            console.print(f"[yellow]{Rudystats.name} succeeded in blocking your attack, {dodo} damage dealt[/]")
            time.sleep(2)

        if enemy != choice and enemy2 != choice:
            dodo = Rudystats.freehit(damage_dealt)
            console.print(f"[bold green]You landed an attack on {Rudystats.name}'s {choice}, {dodo} damage dealt[/]")
            time.sleep(2)

def attack2(Playerstats,Rudystats):
    console = Console()
    console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
    console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
    console.print("[bold blue]Attack:[/]", style="bold blue")
    if Rudystats.DefenseOptions == 1:
        enemy = randomize(1)
        choice, second_choice = choose(2, "Head", "Chest", "Legs")
        damage_dealt = Playerstats.offense(choice)
        damage_dealt2 = Playerstats.offense(second_choice)
        if enemy == choice:
            dodo = Rudystats.defhit(damage_dealt, choice)
            dodo1 = Rudystats.freehit(damage_dealt2)
            aldo = dodo + dodo1
            console.print(f"[yellow]{Rudystats.name} succeeded in blocking one of your attacks but you managed to land an attack on {Rudystats.hisher} {second_choice}, {aldo} damage dealt[/]")
            time.sleep(2)

        if enemy == second_choice:
            dodo = Rudystats.freehit(damage_dealt)
            dodo1 = Rudystats.defhit(damage_dealt2, second_choice)
            aldo = dodo + dodo1
            console.print(f"[yellow]You managed to land an attack on {Rudystats.name}'s {choice}, but {Rudystats.pronoun} managed to block one of your attacks, {aldo} damage dealt[/]")
            time.sleep(2)

        elif enemy != choice and enemy != second_choice:
            dodo = Rudystats.freehit(damage_dealt)
            dodo1 = Rudystats.freehit(damage_dealt2)
            aldo = dodo + dodo1
            console.print(f"[bold green]You landed an attack on {Rudystats.name}'s {choice} and {second_choice}, {aldo} damage dealt[/]")
            time.sleep(2)

    if Rudystats.DefenseOptions == 2:
        enemy, enemy2 = randomize(2)
        list = [enemy, enemy2]
        choice, second_choice = choose(2, "Head", "Chest", "Legs")
        damage_dealt = Playerstats.offense(choice)
        damage_dealt2 = Playerstats.offense(second_choice)
        if choice in list:
            if second_choice in list:
                dodo = Rudystats.defhit(damage_dealt, choice)
                dodo1 = Rudystats.defhit(damage_dealt2, second_choice)
                aldo = dodo + dodo1
                console.print(f"[yellow]{Rudystats.name} succeeded in blocking all your attacks, {aldo} damage dealt[/]")
                time.sleep(2)
            if second_choice not in list:
                dodo = Rudystats.defhit(damage_dealt, choice)
                dodo1 = Rudystats.freehit(damage_dealt2)
                aldo = dodo + dodo1
                console.print(f"[yellow]You landed an attack on {Rudystats.name}'s {second_choice} but {Rudystats.pronoun} managed to block your other attack, {aldo} damage dealt[/]")
                time.sleep(2)

        elif second_choice in list:
            if choice in list:
                dodo = Rudystats.defhit(damage_dealt, enemy)
                dodo1 = Rudystats.defhit(damage_dealt2, enemy2)
                aldo = dodo + dodo1
                console.print(f"[yellow]{Rudystats.name} succeeded in blocking all your attacks, {aldo} damage dealt[/]")
                time.sleep(2)
            if choice not in list:
                dodo = Rudystats.defhit(damage_dealt2, enemy2)
                dodo1 = Rudystats.freehit(damage_dealt)
                aldo = dodo + dodo1
                console.print(f"[yellow]You landed an attack on {Rudystats.name}'s {choice} but {Rudystats.pronoun} managed to block your other attack, {aldo} damage dealt[/]")
                time.sleep(2)

def defend(Playerstats,Rudystats):
    console = Console()
    if Rudystats.AttackOptions == 1:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Defend:[/]", style="bold blue")
        choice2 = choose(1, "Head", "Chest", "Legs")
        enemy2 = randomize(1)
        damage_dealt = Rudystats.offense(enemy2)
        if Playerstats.Armor == True:
            damage_dealt = damage_dealt - 10
        damage_dealt2 = max(0, damage_dealt)
        if enemy2 == choice2:
            dodo2 = Playerstats.defhit(damage_dealt2, enemy2)
            console.print(f"[green]You succeeded in blocking {Rudystats.name}'s attack, {dodo2} damage dealt[/]")
            time.sleep(2)

        if enemy2 != choice2:
            dodo2 = Playerstats.freehit(damage_dealt2)
            console.print(f"[red]{Rudystats.name} landed an attack on your {enemy2}, {dodo2} damage dealt[/]")
            time.sleep(2)

    elif Rudystats.AttackOptions == 2:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Defend:[/]", style="bold blue")
        choice2 = choose(1, "Head", "Chest", "Legs")
        enemy, enemy2 = randomize(2)
        damage_dealt = Rudystats.offense(enemy2)
        damage_dealtt = Rudystats.offense(enemy)
        if Playerstats.Armor == True:
            damage_dealt -= 10
            damage_dealtt -= 10
        damage_dealt2 = max(0, damage_dealt)
        damage_dealtt2 = max(0, damage_dealtt)

        if enemy2 == choice2:
            dodo2 = Playerstats.defhit(damage_dealt2, enemy2)
            dodo1 = Playerstats.freehit(damage_dealtt2)
            dodo = dodo1 + dodo2
            console.print(f"[yellow]You succeeded in blocking one of {Rudystats.name}'s attacks, but {Rudystats.pronoun} managed to land a hit, {dodo} damage dealt[/]")
            time.sleep(2)

        if enemy == choice2:
            dodo2 = Playerstats.freehit(damage_dealt2)
            dodo1 = Playerstats.defhit(damage_dealtt2, enemy)
            dodo = dodo1 + dodo2
            console.print(f"[yellow]You succeeded in blocking one of {Rudystats.name}'s attacks, but {Rudystats.pronoun} managed to land a hit, {dodo} damage dealt[/]")
            time.sleep(2)

        elif enemy != choice2 and enemy2 != choice2:
            dodo2 = Playerstats.freehit(damage_dealt2)
            dodo1 = Playerstats.freehit(damage_dealtt2)
            dodo = dodo1 + dodo2
            console.print(f"[red]{Rudystats.name} managed to land two attacks on you, {dodo} damage dealt[/]")
            time.sleep(2)

def defend2(Playerstats,Rudystats):
    console = Console()
    if Rudystats.AttackOptions == 1:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Defend:[/]", style="bold blue")
        choice, choice2 = choose(2, "Head", "Chest", "Legs")
        enemy2 = randomize(1)
        damage_dealt = Rudystats.offense(enemy2)
        if Playerstats.Armor == True:
            damage_dealt = damage_dealt - 10
        damage_dealt2 = max(0, damage_dealt)
        if enemy2 == choice2 or enemy2 == choice:
            dodo2 = Playerstats.defhit(damage_dealt2, enemy2)
            console.print(f"[green]You succeeded in blocking {Rudystats.name}'s attack, {dodo2} damage dealt[/]")
            time.sleep(2)

        if enemy2 != choice2 and enemy2 != choice:
            dodo2 = Playerstats.freehit(damage_dealt2)
            console.print(f"[red]{Rudystats.name} landed an attack on your {enemy2}, {dodo2} damage dealt[/]")
            time.sleep(2)

    elif Rudystats.AttackOptions == 2:
        console.print(f"HP : [bold green]{Playerstats.Health}[/]", style="bold green", end =" ")
        console.print(f"                        {Rudystats.name} HP : [bold red]{Rudystats.Health}[/]", style="bold red")
        console.print("[bold blue]Defend:[/]", style="bold blue")
        choice, choice2 = choose(2, "Head", "Chest", "Legs")
        list = [choice, choice2]
        enemy, enemy2 = randomize(2)
        damage_dealt = Rudystats.offense(enemy2)
        damage_dealtt = Rudystats.offense(enemy)
        if Playerstats.Armor == True:
            damage_dealt -= 10
            damage_dealtt -= 10
        damage_dealt2 = max(0, damage_dealt)
        damage_dealtt2 = max(0, damage_dealtt)
        if enemy in list:
            if enemy2 in list:
                dodo = Playerstats.defhit(damage_dealt2, enemy2)
                dodo1 = Playerstats.defhit(damage_dealtt2, enemy)
                aldo = dodo + dodo1
                console.print(f"[green]You succeeded in blocking all {Rudystats.name}'s attacks, {aldo} damage dealt[/]")
                time.sleep(2)
            if enemy2 not in list:
                dodo = Playerstats.freehit(damage_dealt2)
                dodo1 = Playerstats.defhit(damage_dealtt2, enemy)
                aldo = dodo + dodo1
                console.print(f"[yellow]{Rudystats.name} landed an attack on your {enemy2} but you managed to block {Rudystats.hisher} other attack, {aldo} damage dealt[/]")
                time.sleep(2)

        elif enemy2 in list:
            if enemy in list:
                dodo = Playerstats.defhit(damage_dealt2, enemy2)
                dodo1 = Playerstats.defhit(damage_dealtt2, enemy)
                aldo = dodo + dodo1
                console.print(f"[green]You succeeded in blocking all {Rudystats.name}'s attacks, {aldo} damage dealt[/]")
                time.sleep(2)
            if enemy not in list:
                dodo = Playerstats.defhit(damage_dealt2, enemy2)
                dodo1 = Playerstats.freehit(damage_dealtt2)
                aldo = dodo + dodo1
                console.print(f"[yellow]{Rudystats.name} landed an attack on your {enemy} but you managed to block {Rudystats.name}'s other attack, {aldo} damage dealt[/]")
                time.sleep(2)

def fight(Playerstats, Rudystats):
    console = Console()
    console.print("[bold magenta]Heads or tails?[/]")
    answer = choose(1, "Heads","Tails")
    x = random.choice(["Heads","Tails"])
    if answer == x:
        console.print(f"[bold green]It's {x}! You go first.[/]")
        time.sleep(2)
        while Playerstats.Health > 0 and Rudystats.Health > 0:
            if Playerstats.AttackOptions > 1:
                attack2(Playerstats,Rudystats)
            elif Playerstats.AttackOptions == 1:
                attack(Playerstats, Rudystats)
            if Rudystats.Health <= 0:
                console.print(random.choice([
                    f"[bold green]{Rudystats.name} stumbles and falls to the floor, you win![/]",
                    f"[bold green]{Rudystats.name} faints and falls to the floor, you win![/]",
                    f"[bold green]With a powerful punch, {Rudystats.name} drops. You win![/]"
                ]))
                time.sleep(1)
                if Playerstats.Attplus == True:
                    Playerstats.Attack -= 2
                if Playerstats.Defplus == True:
                    Playerstats.Defense -= 2
                if Playerstats.Hpplus == True:
                    Playerstats.Health -= 5
                Playerstats.Attplus = False
                Playerstats.Defplus = False
                Playerstats.Hpplus = False
                Playerstats.Armor = False
                break
            console.print(f"[bold cyan]It's {Rudystats.name}'s turn[/]")
            time.sleep(1)
            if Playerstats.DefenseOptions > 1:
                defend2(Playerstats, Rudystats)
            elif Playerstats.DefenseOptions == 1:
                defend(Playerstats, Rudystats)
            if Playerstats.Health <= 0:
                console.print(random.choice([
                    "[bold red]You stumble and fall to the floor, you lose.[/]",
                    f"[bold red]A punch from {Rudystats.name} sends you flying to the floor, you lose.[/]",
                    "[bold red]You feel your consciousness fading away and fall to the ground. You lose.[/]"
                ]))
                time.sleep(1)
                if Playerstats.Attplus == True:
                    Playerstats.Attack -= 2
                if Playerstats.Defplus == True:
                    Playerstats.Defense -= 2
                if Playerstats.Hpplus == True:
                    Playerstats.Health -= 5
                Playerstats.Attplus = False
                Playerstats.Defplus = False
                Playerstats.Hpplus = False
                Playerstats.Armor = False
                break
            console.print("[bold green]It's your turn![/]")
            time.sleep(1)
            continue

    if answer != x:
        console.print(f"[bold yellow]It's {x}! Your opponent goes first.[/]")
        time.sleep(2)
        while Playerstats.Health > 0 and Rudystats.Health > 0:
            if Playerstats.DefenseOptions > 1:
                defend2(Playerstats, Rudystats)
            elif Playerstats.DefenseOptions == 1:
                defend(Playerstats, Rudystats)
            if Playerstats.Health <= 0:
                console.print(random.choice([
                    "[bold red]You stumble and fall to the floor, you lose.[/]",
                    f"[bold red]A punch from {Rudystats.name} sends you flying to the floor, you lose.[/]",
                    "[bold red]You feel your consciousness fading away and fall to the ground. You lose.[/]"
                ]))
                time.sleep(1)
                if Playerstats.Attplus == True:
                    Playerstats.Attack -= 2
                if Playerstats.Defplus == True:
                    Playerstats.Defense -= 2
                if Playerstats.Hpplus == True:
                    Playerstats.Health -= 5
                Playerstats.Attplus = False
                Playerstats.Defplus = False
                Playerstats.Hpplus = False
                Playerstats.Armor = False
                break
            console.print("[bold green]It's your turn![/]")
            time.sleep(1)
            if Playerstats.AttackOptions > 1:
                attack2(Playerstats,Rudystats)
            elif Playerstats.AttackOptions == 1:
                attack(Playerstats, Rudystats)
            if Rudystats.Health <= 0:
                console.print(random.choice([
                    f"[bold green]{Rudystats.name} stumbles and falls to the floor, you win![/]",
                    f"[bold green]{Rudystats.name} faints and falls to the floor, you win![/]",
                    f"[bold green]With a powerful punch, {Rudystats.name} drops. You win![/]"
                ]))
                time.sleep(1)
                if Playerstats.Attplus == True:
                    Playerstats.Attack -= 2
                if Playerstats.Defplus == True:
                    Playerstats.Defense -= 2
                if Playerstats.Hpplus == True:
                    Playerstats.Health -= 5
                Playerstats.Attplus = False
                Playerstats.Defplus = False
                Playerstats.Hpplus = False
                Playerstats.Armor = False
                break
            console.print(f"[bold cyan]It's {Rudystats.name}'s turn[/]")
            time.sleep(1)
            continue

def choose(n : int,*args):
    console = Console()
    if n == 1:
        while True:
            d = 1
            for word in args:
                console.print(f"{d}. [cyan]{word}[/]")
                d += 1
            try:
                x = Prompt.ask("[bold blue]Choose an option [/]")
                if x == "1":
                    return args[0]
                if x == "2":
                    return args[1]
                if x == "3":
                    return args[2]
                if x == "4":
                    return args[3]
                if x == "5":
                    return args[4]
                if x == "6":
                    return args[5]
                if x == "7":
                    return args[6]
                if x == "8":
                    return args[7]
                if x == "9":
                    return args[8]
                if x == "10":
                    return args[9]
                if x == "11":
                    return args[10]
                else:
                    print("Invalid Option!")
                    time.sleep(1.5)
                    continue
            except (IndexError,ValueError):
                print("Invalid Input!")
                time.sleep(1.5)
                continue


    elif n == 2:
        while True:
            d = 1
            for word in args:
                console.print(f"{d}. [cyan]{word}[/]")
                d += 1
            x = Prompt.ask("[bold blue]Choose two options (format: _ and _)[/]").lower()
            if x == "1 and 2" or x == "2 and 1":
                return args[0],args[1]
            if x == "1 and 3" or x == "3 and 1":
                return args[0],args[2]
            if x == "2 and 3" or x == "3 and 2" :
                return args[2],args[1]
            else:
                print("Invalid option")
                time.sleep(1.5)
                continue


def save(name: str, *args):
    global Inventory
    with open(f"{name}.csv", "w") as file:
        writer = csv.DictWriter(file, fieldnames=["Level", "Attack", "Health", "Defense", "Defense Options", "Attack Options", "Inventory"])
        writer.writeheader()
        writer.writerow({"Level" : args[5], "Attack" : args[0], "Health" : args[1], "Defense" : args[2], "Defense Options" : args[3], "Attack Options" : args[4], "Inventory" : Inventory})

def randomize(number: int):
    if number == 1:
        single = random.choice(["Head", "Chest", "Legs"])
        return single
    elif number == 2:
        one, two = random.sample(["Head", "Chest", "Legs"], k=2)
        return one, two

def shop(playerstats):
    console = Console()
    global Inventory
    x = choose(1, "Items", "Upgrades", "Return")
    if x == "Items":
        console.print("[bold yellow]Effects last for 1 match, maximum of 1 item usage per match[/]")
        console.print("""
[bold blue]- Strength potion (Adds 2 attack) = 20 gold coins[/]
[bold blue]- Resilience Potion (Adds 2 defense) = 20 gold coins[/]
[bold blue]- Honey (Adds 20 HP) = 50 Gold coins[/]
[bold blue]- Armor (Cuts damage taken by 10) = 200 gold coins[/]
        """)
        console.print(f"[bold green]You have {Inventory['Gold']} gold coins[/]")
        console.print("[bold blue]What would you like to purchase?[/]")
        while True:
            x = choose(1, "Strength Potion", "Resilience Potion", "Honey", "Armor", "Return")
            if x == "Return":
                break
            cost = 0
            if x == "Strength Potion" or x == "Resilience Potion":
                cost = 20
            elif x == "Honey":
                cost = 50
            elif x == "Armor":
                cost = 200

            if Inventory["Gold"] >= cost:
                Inventory["Gold"] -= cost
                Inventory[x] = Inventory.get(x, 0) + 1
                console.print(f"[bold green]Purchased {x}. You have {Inventory['Gold']} gold coins left.[/]")
            else:
                console.print("[bold red]Not enough gold coins![/]")

            console.print("[bold blue]Anything else?[/]")
            y = choose(1, "Yes", "No")
            if y == "No":
                break

    if x == "Upgrades":
        console.print("""
[bold blue]Upgrades[/]
 - [bold blue]Attack : 30 gold per 1 attack[/]
 - [bold blue]Defense : 30 gold per 1 Defense[/]
 - [bold blue]HP : 50 gold per 9 HP[/]
 - [bold blue]Attack Options Upgrade: 400 gold[/]
 - [bold blue]Defense Options Upgrade: 400 gold[/]
        """)
        console.print(f"[bold green]You have {Inventory['Gold']} gold coins[/]")
        console.print("[bold blue]What would you like to purchase?[/]")
        options = ["Attack", "Defense", "Health", "Attack Options", "Defense Options", "Return"]
        while True:
            choice = choose(1, *options)
            if choice == "Attack":
                try:
                    x = int(input("Quantity : "))
                    y = x * 30
                    if Inventory["Gold"] >= y:
                        Inventory["Gold"] -= y
                        playerstats.Attack += x
                        console.print(f"[bold green]Upgraded {choice} by {x}. You have {Inventory['Gold']} gold coins left.[/]")
                    else:
                        console.print("[bold red]Not enough gold coins![/]")
                except ValueError:
                    console.print("[bold red]Input a round number next time![/]")
                    time.sleep(1)
                    continue

            if choice == "Defense":
                try:
                    x = int(input("Quantity : "))
                    y = x * 30
                    if Inventory["Gold"] >= y:
                        Inventory["Gold"] -= y
                        playerstats.Defense += x
                        console.print(f"[bold green]Upgraded {choice} by {x}. You have {Inventory['Gold']} gold coins left.[/]")
                    else:
                        console.print("[bold red]Not enough gold coins![/]")
                except ValueError:
                    console.print("[bold red]Input a round number next time![/]")
                    time.sleep(1)
                    continue

            if choice == "Health":
                try:
                    x = int(input("Quantity :(inputting 1 means purchasing 9 HP)"))
                    z = 9 * x
                    y = x * 50
                    if Inventory["Gold"] >= y:
                        Inventory["Gold"] -= y
                        playerstats.Health += z
                        console.print(f"[bold green]Upgraded {choice} by {z}. You have {Inventory['Gold']} gold coins left.[/]")
                    else:
                        console.print("[bold red]Not enough gold coins![/]")

                except ValueError:
                    console.print("[bold red]Input a round number next time![/]")
                    time.sleep(1)
                    continue

            if choice == "Attack Options":
                if Inventory["Gold"] >= 400:
                    Inventory["Gold"] -= 400
                    playerstats.AttackOptions += 1
                    options.remove("Attack Options")
                    console.print(f"[bold green]Upgraded {choice} by {1}. You have {Inventory['Gold']} gold coins left.[/]")
                else:
                    console.print("[bold red]Not enough gold coins![/]")

            if choice == "Defense Options":
                if Inventory["Gold"] >= 400:
                    Inventory["Gold"] -= 400
                    playerstats.DefenseOptions += 1
                    options.remove("Defense Options")
                    console.print(f"[bold green]Upgraded {choice} by {1}. You have {Inventory['Gold']} gold coins left.[/]")
                else:
                    console.print("[bold red]Not enough gold coins![/]")

            if choice == "Return":
                break

            console.print("[bold blue]Anything else?[/]")
            y = choose(1, "Yes", "No")
            if y == "No":
                break

def sequence(Playerstats,Rudystats):
    console = Console()
    while True:
        x = int(Playerstats.Health)
        y = int(Rudystats.Health)
        fight(Playerstats,Rudystats)
        if Playerstats.Health <= 0:
            dodo = choose(1, "Rematch", "Exit")
            Playerstats.Health = x
            Rudystats.Health = y
            time.sleep(1)
            if dodo == "Exit":
                break
            continue
        elif Rudystats.Health <= 0:
            Rudystats.superpass = True
            Playerstats.Health = x
            Rudystats.Health = y
            Rudystats.Pass = True
            time.sleep(0.5)
            if Rudystats.moneyalarm == True:
                console.print(f"[bold green]Reward : {Rudystats.money} Gold Coins[/]")
                Rudystats.moneyalarm = False
                time.sleep(1)
                Inventory["Gold"] += Rudystats.money
            if Rudystats.moneyalarm == False:
                if Rudystats.levelalarm == True:
                    Playerstats.Level += 1
                    Rudystats.levelalarm = False
            break

def level(*args):
    console = Console()
    list = []
    for name in args:
        if name.uppass == True:
            list.append(name.name)
    enemy = choose(1, *list, "Return")
    if enemy == "Milo":
        console.print(Panel(f"""
[bold blue]Level 1[/]: [orange3]Milo, the Novice Fighter[/]
[blue]Origin[/]: [bright_red]Newcomer to the local fighting circuit.[/]
[blue]Stats:[/]
Attack: [green]2[/]
Defense: [yellow]1[/]
HP: [red]8[/]
Attack Options: [pale_turquoise1]1[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Milo[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[1])

    elif enemy == "Zara":
        console.print(Panel(f"""
[bold blue]Level 2[/]: [orange3]Zara, the Aspiring Warrior[/]
[blue]Origin[/]: [bright_red]Young warrior training for official matches.[/]
[blue]Stats:[/]
Attack: [green]3[/]
Defense: [yellow]2[/]
HP: [red]10[/]
Attack Options: [pale_turquoise1]1[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Zara[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[2])

    elif enemy == "Thorne":
        console.print(Panel(f"""
[bold blue]Level 3[/]: [orange3]Thorne, the Seasoned Fighter[/]
[blue]Origin[/]: [bright_red]Experienced competitor with a solid record.[/]
[blue]Stats:[/]
Attack: [green]5[/]
Defense: [yellow]4[/]
HP: [red]15[/]
Attack Options: [pale_turquoise1]1[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Thorne[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[3])

    elif enemy == "Elara":
        console.print(Panel(f"""
[bold blue]Level 4[/]: [orange3]Elara, the Skilled Gladiator[/]
[blue]Origin[/]: [bright_red]Skilled fighter known for tactical prowess.[/]
[blue]Stats:[/]
Attack: [green]7[/]
Defense: [yellow]6[/]
HP: [red]20[/]
Attack Options: [pale_turquoise1]1[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Elara[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[4])

    elif enemy == "Kael":
        console.print(Panel(f"""
[bold blue]Level 5[/]: [orange3]Kael, the Cunning Rogue[/]
[blue]Origin[/]: [bright_red]Stealthy fighter with a knack for surprise attacks.[/]
[blue]Stats:[/]
Attack: [green]10[/]
Defense: [yellow]8[/]
HP: [red]25[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Kael[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[5])

    elif enemy == "Morgath":
        console.print(Panel(f"""
[bold blue]Level 6[/]: [orange3]Morgath, the Dark Sorcerer[/]
[blue]Origin[/]: [bright_red]Master of dark magic with a variety of spells.[/]
[blue]Stats:[/]
Attack: [green]15[/]
Defense: [yellow]3[/]
HP: [red]50[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Morgath[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[6])

    elif enemy == "Seraphine":
        console.print(Panel(f"""
[bold blue]Level 7[/]: [orange3]Seraphine, the Celestial Guardian[/]
[blue]Origin[/]: [bright_red]Angelic being with divine powers.[/]
[blue]Stats:[/]
Attack: [green]15[/]
Defense: [yellow]8[/]
HP: [red]55[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]1[/]
        """, title="[bold blue]Seraphine[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[7])

    elif enemy == "Draven":
        console.print(Panel(f"""
[bold blue]Level 8[/]: [orange3]Draven, the Dragon Rider[/]
[blue]Origin[/]: [bright_red]Elite warrior with a dragon companion.[/]
[blue]Stats:[/]
Attack: [green]20[/]
Defense: [yellow]15[/]
HP: [red]85[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]2[/]
        """, title="[bold blue]Draven[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[8])

    elif enemy == "Xander":
        console.print(Panel(f"""
[bold blue]Level 9[/]: [orange3]Xander, the Legendary Warlord[/]
[blue]Origin[/]: [bright_red]Renowned warlord with unrivaled combat skills.[/]
[blue]Stats:[/]
Attack: [green]35[/]
Defense: [yellow]10[/]
HP: [red]100[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]2[/]
        """, title="[bold blue]Xander[/]", expand=False))
        time.sleep(5)
        console.print("[bold blue]Good luck![/]")
        sequence(args[0], args[9])

    elif enemy == "Auron":
        console.print(Panel(f"""
        [bold red]THE FINAL BOSS![/]
[bold red]Level 10[/]: [orange3]Auron, the Ancient Titan[/]
[blue]Origin[/]: [bright_red]Mythical giant with overwhelming power and endurance.[/]
[blue]Stats:[/]
Attack: [green]35[/]
Defense: [yellow]25[/]
HP: [red]200[/]
Attack Options: [pale_turquoise1]2[/]
Defense Options: [plum2]2[/]
        """, title="[bold red]Auron[/]", expand=False))
        time.sleep(5)
        console.print("[bold red]Stay alive...[/]")
        sequence(args[0], args[10])


def conditions(*args):
    x = 0
    y = 1
    for _ in range(10):
        if args[x].Pass == True:
            args[y].uppass = True
            x += 1
            y += 1

def main():
    global Inventory
    console = Console()

    Rudystats = Human(1, 1, 5, 1, 1,"Rudy","he", 60)
    Playerstats = Human(1, 1, 5, 1, 1, "dodo","he", 100, 0)
    Milostats = Human(2, 1, 8, 1, 1,"Milo","he", 100)
    Zarastats = Human(3, 2, 10, 1, 1,"Zara","she", 150)
    Thornestats = Human(5, 4, 15, 1, 1,"Thorne","she", 250)
    Elarastats = Human(7, 6, 20, 1, 1,"Elara", "she",350)
    Kaelstats = Human(10, 8, 25, 1, 2, "Kael","he", 400)
    Morgathstats = Human(15, 3, 50, 1, 2,"Morgath","he", 400)
    Seraphinestats = Human(15, 8, 55, 1, 2, "Seraphine","she", 500)
    Dravenstats = Human(20, 15, 85, 2, 2, "Draven","he", 600)
    Xanderstats = Human(35, 10, 100, 2, 2, "Xander","he", 1000)
    Auronstats = Human(20, 45, 500, 2, 2, "Auron","he", 1000)

    if len(sys.argv) < 2:
        console.print("[bold blue]Hello user![/]")
        time.sleep(1)
        console.print(
            """
[bold blue]Welcome to the [/][bold orange]game[/][bold blue]! Your goal is to outsmart your opponent by strategically [/][bold orange]attacking[/][bold blue] and [/][bold orange]defending[/].[bold blue] You have three attack options: [/][bold orange]Chest[/][bold blue],[/][bold orange] Head[/][bold blue], and [/][bold orange]Legs[/][bold blue]. Similarly, you must choose the right spot to defend against your opponent's [/][bold orange]attacks[/][bold blue].
            """
        )
        time.sleep(8)
        console.print("""
[bold blue]Here are your starting stats:[/]
  [bold orange]Attack:[/] 1
  [bold orange]HP:[/] 5
  [bold orange]Defense:[/] 1
  [bold orange]Defense Options:[/] 1
  [bold orange]Attack Options:[/] 1

[bold red]Important: Attacking the Head gives you a critical hit, which does twice your normal attack damage![/]
        """)
        time.sleep(7)
        console.print("[bold blue]As you progress through levels, you'll earn [/][gold3]gold coins[/][bold blue] that you can use to[/][bold orange] upgrade[/][bold blue] your fighter or [/][bold orange]buy items[/][bold blue] for future battles.[/]")
        time.sleep(4)
        console.print("[bold blue]For your first challenge, you’ll be facing your childhood friend, [/][bold orange]Rudy[/][bold blue]. Good luck![/]")
        time.sleep(3)
        console.print("[bold blue](You often play with Rudy since you were little, so both of you have the same stats)[/]")
        time.sleep(3)
        console.print("[bright_red]Are you ready?[/]")
        time.sleep(0.5)
        while True:
            console.print("[pale_green1]Yes[/]")
            console.print("or")
            console.print("[pale_green1]Yes[/]")
            x = input().lower()
            if x == "yes":
                break
            else:
                console.print("[red3]YOU HAVE NO OPTION BUT TO SAY 'YES'!")
                time.sleep(1)
                continue

        while True:
            x = int(Playerstats.Health)
            y = int(Rudystats.Health)
            fight(Playerstats,Rudystats)
            if Playerstats.Health <= 0:
                choose(1, "Rematch")
                Playerstats.Health = x
                Rudystats.Health = y
                time.sleep(1)
                continue
            elif Rudystats.Health <= 0:
                Playerstats.Health = x
                Rudystats.Health = y
                break
        console.print("[dark_slate_gray1]Reward : [/][gold3]60 Gold Coins[/]")
        Rudystats.Pass = True
        conditions(Rudystats, Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
        time.sleep(1)
        Inventory["Gold"] += 60
        Playerstats.Level += 1
        console.print("[bold blue]Rudy was just the beginning. Many more challengers await you, each [/][bold orange]stronger[/][bold blue] than the last. Hone your [/][bold orange]skills[/][bold blue], grow in [/][bold orange]strength[/][bold blue], and prove you have what it takes to [/][red3]conquer them all![/]")
        time.sleep(3)
        console.print("[bold blue]In the [/][bold orange]shop[/][bold blue], you can upgrade your [/][bold orange]attributes[/][bold blue] or [/][bold orange]buy items[/][bold blue] for future battles using [/][gold3]gold coins[/][bold blue] you earned through battle[/]")
        time.sleep(2)
        shop(Playerstats)
        time.sleep(1)
        console.print("[bold blue]Any items you've purchased will be added to your [/][bold orange]inventory[/][bold blue],where you can [/][bold orange]use [/][bold blue]or [/][bold orange]consume [/][bold blue]those items.")
        time.sleep(3)
        inventoryy(Inventory,Playerstats)
        Playerstats.check()
        console.print("[spring_green1]Good luck in defeating all your enemies![/]")
        time.sleep(2)
        while True:
            console.print("[bold blue]MAIN MENU[/]")
            dum = choose(1,"Fight!", "Shop", "Inventory", "Save", "Current Stats", "Save and exit")
            if Auronstats.uppass == True:
                break
            if dum == "Fight!":
                level(Playerstats,Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
                conditions(Rudystats, Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
            elif dum == "Shop":
                shop(Playerstats)
            elif dum == "Inventory":
                inventoryy(Inventory, Playerstats)
                Playerstats.check()
            elif dum == "Save":
                x = input("Name? ")
                save(x, Playerstats.Attack, Playerstats.Health, Playerstats.Defense, Playerstats.DefenseOptions, Playerstats.AttackOptions, Playerstats.Level)
                time.sleep(2)
                console.print("[bold green]Current progress saved![/]")
            elif dum == "Current Stats":
                console.print(f"""
[bold orange]Attack:[/] {Playerstats.Attack}
[bold orange]HP:[/] {Playerstats.Health}
[bold orange]Defense:[/] {Playerstats.Defense}
[bold orange]Defense Options:[/] {Playerstats.DefenseOptions}
[bold orange]Attack Options:[/] {Playerstats.AttackOptions}
                        """)
                time.sleep(3)
            elif dum == "Save and exit":
                x = input("Name? ")
                save(x, Playerstats.Attack, Playerstats.Health, Playerstats.Defense, Playerstats.DefenseOptions, Playerstats.AttackOptions, Playerstats.Level)
                time.sleep(2)
                console.print("[bold green]Current progress saved![/]")
                sys.exit("Thank you for playing!")

    elif len(sys.argv) == 2:
        alpha = sys.argv[1]
        lists = []
        try:
            with open(f"{alpha}.csv") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    lists.append({"Level" : row["Level"], "Attack" : row["Attack"], "Health" : row["Health"], "Defense" : row["Defense"], "Defense Options" : row["Defense Options"], "Attack Options" : row["Attack Options"], "Inventory" : row["Inventory"]})
                for data in lists:
                    Playerstats.Attack = int(data["Attack"])
                    Playerstats.Health = int(data["Health"])
                    Playerstats.Defense = int(data["Defense"])
                    Playerstats.DefenseOptions = int(data["Defense Options"])
                    Playerstats.AttackOptions = int(data["Attack Options"])
                    Playerstats.Level = int(data["Level"])
                    Inventory = eval(data["Inventory"])
        except FileNotFoundError:
            sys.exit(f"[bold red]{alpha} savefile does not exist[/]")

        count = 0
        enemy = 0
        enemylist = [Rudystats, Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats]
        for _ in range(11):
            if Playerstats.Level == count:
                break
            elif Playerstats.Level != count:
                enemylist[enemy].Pass = True
                enemylist[enemy].moneyalarm = False
                conditions(Rudystats,Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
                enemy += 1
                count += 1

        while True:
            if Auronstats.superpass == True:
                console.print("[bold green]Congratulations! You have defeated all the enemies![/]")
                time.sleep(2)
                console.print("[bold blue]Thank you for playing![/]")
                os.remove(f"{sys.argv[1]}.csv")
                sys.exit(1)
            console.print("[bold blue]MAIN MENU[/]")
            dum = choose(1,"Fight!", "Shop", "Inventory", "Save", "Current Stats", "Save and exit")
            if dum == "Fight!":
                level(Playerstats,Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
                conditions(Rudystats, Milostats, Zarastats, Thornestats, Elarastats, Kaelstats, Morgathstats, Seraphinestats, Dravenstats, Xanderstats, Auronstats)
            elif dum == "Shop":
                shop(Playerstats)
            elif dum == "Inventory":
                inventoryy(Inventory, Playerstats)
                Playerstats.check()
            elif dum == "Save":
                save(sys.argv[1], Playerstats.Attack, Playerstats.Health, Playerstats.Defense, Playerstats.DefenseOptions, Playerstats.AttackOptions, Playerstats.Level)
                time.sleep(2)
                console.print("[bold green]Current progress saved![/]")
            elif dum == "Current Stats":
                console.print(f"""
    [bold orange]Attack:[/] {Playerstats.Attack}
    [bold orange]HP:[/] {Playerstats.Health}
    [bold orange]Defense:[/] {Playerstats.Defense}
    [bold orange]Defense Options:[/] {Playerstats.DefenseOptions}
    [bold orange]Attack Options:[/] {Playerstats.AttackOptions}
                        """)
                time.sleep(3)
            elif dum == "Save and exit":
                save(sys.argv[1], Playerstats.Attack, Playerstats.Health, Playerstats.Defense, Playerstats.DefenseOptions, Playerstats.AttackOptions, Playerstats.Level)
                time.sleep(2)
                console.print("[bold green]Current progress saved![/]")
                console.print("[bold blue]Thank you for playing![/]")
                sys.exit()

    else:
        sys.exit("Valid commands : 'python project.py' or 'python project.py {name}'")


if __name__ == "__main__":
    main()


