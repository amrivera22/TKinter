import tkinter as tk

def create_main_window():
    root = tk.Tk()
    root.title("Hello World Application")
    root.geometry("320x140")

    label = tk.Label(root, text="Hello, World!")
    label.pack(pady=20)

    close_btn = tk.Button(root,text="Close", command=root.destroy)
    close_btn.pack(pady=6)

    root.mainloop()

def main():
    from gui import create_main_window
    create_main_window()

if __name__ == "__main__":
    main()
