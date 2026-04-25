def user_input():
    print("Choose your weapon from:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    opt = ['ROCK','PAPER','SCISSORS','1','2','3']
    while True:
        user = input("Enter your choice: ").strip().upper()
        if user in opt:
            return user
        print("Enter valid choice.")
