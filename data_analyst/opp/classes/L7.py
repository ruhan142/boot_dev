def main() -> None:
    brawler_1 = Brawler("Aragorn" , 4 , 4)
    brawler_2 = Brawler("Gimli" , 2 , 7)
    brawler_3 = Brawler("Legolas" , 7 , 7)
    brawler_4 = Brawler("Frodo" , 3 , 2)

    fight(brawler_1 , brawler_2)
    fight(brawler_3 , brawler_4)

# don't touch below this line


class Brawler:
    def __init__(self, name: str, speed: int, strength: int) -> None:
        self.name = name
        self.speed = speed
        self.strength = strength
        self.power = speed * strength


def fight(attacker: Brawler, defender: Brawler) -> None:
    print(f"{attacker.name}: {attacker.power} power")
    print(f"{defender.name}: {defender.power} power")
    if attacker.power > defender.power:
        print(f"{attacker.name} wins!")
    elif attacker.power < defender.power:
        print(f"{defender.name} wins!")
    else:
        print("It's a tie!")
    print("---------------------------------")


main()
