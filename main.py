import tkinter as tk
from view.view import View

def main():
  root = tk.Tk()
  root.wm_attributes('-zoomed', True)  # Open in maximized window

  app = View(root)
  app.grid()
  root.mainloop()

if __name__ == '__main__':
  main()