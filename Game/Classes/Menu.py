
class MENU:
    
    def __init__(self, ISSTARTED):
        
        self.started = bool(ISSTARTED)

    def start_menu(self):

        while self.started:
            
            print("Hello!")
            self.started = False