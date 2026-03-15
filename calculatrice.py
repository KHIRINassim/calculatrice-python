"""
Calculatrice Python - Mini projet
"""


def additionner(a, b):
    """Additionne deux nombres."""
    return a + b


def soustraire(a, b):
    """Soustrait b de a."""
    return a - b


def multiplier(a, b):
    """Multiplie deux nombres."""
    return a * b


def diviser(a, b):
    """Divise a par b. Lève une erreur si b vaut 0."""
    if b == 0:
        raise ValueError("Erreur : division par zéro impossible.")
    return a / b


def afficher_menu():
    """Affiche le menu principal."""
    print("\n==========================")
    print("       CALCULATRICE       ")
    print("==========================")
    print("  1. Addition             ")
    print("  2. Soustraction         ")
    print("  3. Multiplication       ")
    print("  4. Division             ")
    print("  5. Quitter              ")
    print("==========================")


def saisir_nombre(message):
    """Demande un nombre à l'utilisateur avec gestion d'erreur."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("/!\\ Veuillez entrer un nombre valide.")


def main():
    """Boucle principale de la calculatrice."""
    print("Bienvenue dans la Calculatrice !")

    while True:
        afficher_menu()
        choix = input("\nVotre choix (1-5) : ").strip()

        if choix == "5":
            print("Au revoir !")
            break

        if choix not in ("1", "2", "3", "4"):
            print("/!\\ Choix invalide, reessayez.")
            continue

        a = saisir_nombre("Premier nombre  : ")
        b = saisir_nombre("Deuxième nombre : ")

        try:
            if choix == "1":
                resultat = additionner(a, b)
                op = "+"
            elif choix == "2":
                resultat = soustraire(a, b)
                op = "-"
            elif choix == "3":
                resultat = multiplier(a, b)
                op = "×"
            elif choix == "4":
                resultat = diviser(a, b)
                op = "÷"

            print(f"\n>> {a} {op} {b} = {resultat}")

        except ValueError as e:
            print(f"\nERREUR : {e}")


if __name__ == "__main__":
    main()
