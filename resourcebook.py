# Resource book class (To be imported in the engine)
class resourcebook:

    def __init__(self):
        self.name = "Vengeance Resource Book"
        self.version = "1.0"

    def run(self):
        print("\nOpened the Vengeance Engine Resource Book.\n")
        print("This is a: GUIDE to popular OPENINGS and GAMBITS(Using UCI notation).")
        bookclose = "0"
        while bookclose != "1":
            print("\nPress 1 for OPENINGS and 2 for GAMBITS.")
            choice = input(">> ")
            if choice == "1":
                print("""
                ========== VENGEANCE OPENING DATABASE ==========
        
                Italian Game: e2e4 e7e5 g1f3 b8c6 f1c4
                Ruy Lopez: e2e4 e7e5 g1f3 b8c6 f1b5
                Sicilian Defense: e2e4 c7c5
                Queen's Gambit: d2d4 d7d5 c2c4
                French Defense: e2e4 e7e6 d2d4 d7d5
                London System: d2d4 g8f6 c1f4
                Caro-Kann Defense: e2e4 c7c6 d2d4 d7d5
                Scandinavian Defense: e2e4 d7d5
                King's Indian Defense: d2d4 g8f6 c2c4 g7g6
                Dutch Defense: d2d4 f7f5
                English Opening: c2c4
                Réti Opening: g1f3 d7d5 c2c4
                Four Knights Game: e2e4 e7e5 g1f3 b8c6 b1c3 g8f6
                Pirc Defense: e2e4 d7d6 d2d4 g8f6 b1c3 g7g6
                Scotch Game: e2e4 e7e5 g1f3 b8c6 d2d4
                Vienna Game: e2e4 e7e5 b1c3
                Queen's Indian Defense: d2d4 g8f6 c2c4 e7e6 g1f3 b7b6
                Nimzo-Indian Defense: d2d4 g8f6 c2c4 e7e6 b1c3 f8b4
                Slav Defense: d2d4 d7d5 c2c4 c7c6
                Grünfeld Defense: d2d4 g8f6 c2c4 g7g6 b1c3 d7d5
        
                ================================================
                """)
            if choice == "2":
                print("NOTE: Gambits don't always work. Please make sure to look further into a gambit for more info.")
                print("""
                ========== VENGEANCE GAMBIT DATABASE ==========
        
                WHITE GAMBITS
                -------------
        
                King's Gambit: e2e4 e7e5 f2f4
                Queen's Gambit: d2d4 d7d5 c2c4
                Danish Gambit: e2e4 e7e5 d2d4 e5d4 c2c3
                Evans Gambit: e2e4 e7e5 g1f3 b8c6 f1c4 f8c5 b2b4
                Smith-Morra Gambit: e2e4 c7c5 d2d4 c5d4 c2c3
                Scotch Gambit: e2e4 e7e5 g1f3 b8c6 d2d4 e5d4 f1c4
                Vienna Gambit: e2e4 e7e5 b1c3 g8f6 f2f4
                Blackmar-Diemer Gambit: d2d4 d7d5 e2e4 d5e4 b1c3
                Tennison Gambit: g1f3 d7d5 e2e4
                Halloween Gambit: e2e4 e7e5 g1f3 b8c6 b1c3 g8f6 f3e5
                Jerome Gambit: e2e4 e7e5 g1f3 b8c6 f1c4 f8c5 c4f7
                Milner-Barry Gambit: e2e4 e6 d4 d5 e5 c5 c3 b6
                Wing Gambit: e2e4 c7c5 b2b4
                Göring Gambit: e2e4 e7e5 g1f3 b8c6 d2d4 e5d4 c2c3
                Bird Gambit: f2f4 e7e5 f4e5
                Rousseau Gambit: e2e4 e7e5 g1f3 b8c6 f1c4 f7f5
        
                BLACK GAMBITS
                --------------
        
                Budapest Gambit: d2d4 g8f6 c2c4 e7e5
                Benko Gambit: d2d4 g8f6 c2c4 c7c5 d4d5 b7b5
                Albin Countergambit: d2d4 d7d5 c2c4 e7e5
                Englund Gambit: d2d4 e7e5
                Latvian Gambit: e2e4 e7e5 g1f3 f7f5
                Elephant Gambit: e2e4 e7e5 g1f3 d7d5
                Falkbeer Countergambit: e2e4 e7e5 f2f4 d7d5
                Stafford Gambit: e2e4 e7e5 g1f3 g8f6 f3e5 b8c6
                Black Lion Gambit: d2d4 d7d6 e2e4 g8f6 b1c3 e7e5
                Schliemann Gambit: e2e4 e7e5 g1f3 b8c6 f1b5 f7f5
        
                ================================================
                """)
            print("Press 0 to view the book again, press 1 to continue to the game.")
            bookclose = input(">> ")


