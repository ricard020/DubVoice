
import tkinter as tk
from src.gui.app import AppDoblaje

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = AppDoblaje(root)
        root.mainloop()
    except Exception as e:
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
