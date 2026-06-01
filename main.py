import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from interfaz.app import App

if __name__ == "__main__":
    app = App()
    app.mainloop()
