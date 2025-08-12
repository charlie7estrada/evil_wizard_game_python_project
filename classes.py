# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    # Special moves unique to each class
    def special(self, opponent):
        pass
    
    # Health method that will not exceed max health for each class
    def heal(self):
        if self.health <= self.max_health:
            heal_amount = 20
            self.health = min(self.health + heal_amount, self.max_health)
            print(f"{self.name} healed for {heal_amount} HP!, current health: {self.health}")
        else:
            print("Already max HP!")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def special(self, opponent):
        print("Select a special ability")
        print("1. RAGE")
        print("2. QUICK STRIKE")
        choice = input("Choose a special: ")
        # Rage ability boosts characters attack power
        if choice == "1":
            self.attack_power *= 1.25
            print(f"{self.name} used RAGE BUFF! {self.name} now deals {self.attack_power} damage!")
        # Quick strike allows character to strike 2x at full power
        elif choice == "2":
            quick_strike = self.attack_power * 2
            opponent.health -= quick_strike
            print(f"{self.name} used QUICK STRIKE! {self.name} attacks {opponent.name} for {quick_strike} damage!") 
        else:
            print("Please choose between 1 and 2")

        

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def special(self, opponent):
        print("Select a special ability")
        print("1. BLAST")
        print("2. SAP")
        choice = input("Choose a special: ")
        # Blast attack is a slighly stronger attack
        if choice == "1":
            blast = self.attack_power * 1.25
            opponent.health -= blast
            print(f"{self.name} used BLAST! {self.name} dealt {blast} damage!")
        # Sap steals health from opponent and adds to player health
        elif choice == "2":
            sap = opponent.health * 0.05
            opponent.health -= sap
            self.health += sap
            print(f"{self.name} used SAP! {self.name} stole {sap} health from {opponent.name}") 
        else:
            print("Please choose between 1 and 2")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=25)
        self.dodge = False

    def special(self, opponent):
        print("Select a special ability")
        print("1. DOUBLE SHOT")
        print("2. DODGE")
        choice = input("Choose a special: ")
        # Double shot allows character to strike 2x at full power
        if choice == "1":
            double = self.attack_power * 2
            opponent.health -= double
            print(f"{self.name} used DOUBLE SHOT! {self.name} dealt {double} damage!")
        # Dodge allows character to avoid getting hit
        elif choice == "2":
            self.dodge = True
            print(f"{self.name}  DODGED!")
        else:
            print("Please choose between 1 and 2")

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)
        self.shield = False

    def special(self, opponent):
        print("Select a special ability")
        print("1. HOLY STRIKE")
        print("2. DIVINE SHIELD")
        choice = input("Choose a special: ")
        # Holy strike is a slighly stronger attack
        if choice == "1":
            holy = self.attack_power * 1.5
            opponent.health -= holy
            print(f"{self.name} used DOUBLE SHOT! {self.name} dealt {holy} damage!")
        # Divine shield allows character to negate damage received
        elif choice == "2":
            self.shield = True
            print(f"{self.name} BLOCKED ATTACK!")
        else:
            print("Please choose between 1 and 2")