import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from interfaz.app import App

if __name__ == "__main__":
    App().mainloop()
