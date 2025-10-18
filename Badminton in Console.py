def draw_badminton_racket():
    # Top oval (racket head)
    top = " ______ "
    sides = ["/      \\", "|   O   |"]
    string_rows = ["|  O O  |", "|   O   |"]
    bottom = " \\_____/"
    handle = ["    ||  ", "    ||  ", "    ||  ", "   /  \\"]

    print(" " + top)
    for side in sides:
        print(" " + side)
    for row in string_rows:
        print(" " + row)
    print(" " + bottom)
    for line in handle:
        print(line)

def draw_shuttlecock():
    # Feather part
    feathers = [
        "    /\\  ",
        "   /  \\ ",
        "  / || \\"
    ]
    # Base of shuttlecock
    base = [
        "    ||  ",
        "    ||  ",
        "   /  \\ ",
        "  /____\\"
    ]

    for feather in feathers:
        print(feather)
    for b in base:
        print(b)

def main():
    print("Badminton Racket & Shuttle:")
    draw_badminton_racket()
    print("\n")
    draw_shuttlecock()

if __name__ == "__main__":
    main()