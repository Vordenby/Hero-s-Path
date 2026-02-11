from Classes.Menu import MENU
started = True
while started:
    print("Начать игру? (1 - да)")
    x = int(input())
    if x == 1:
        start = MENU(started)
        start.start_menu()
    started = False