import tkinter as tk

from controller.graph_controller import GraphController
from view.ui import UI


def main():
    root = tk.Tk()

    controller = GraphController()
    view = UI(root, controller)
    controller.set_view(view)

    root.mainloop()


if __name__ == "__main__":
    main()