tkinter-hello-world

A simple Tkinter application that displays a "Hello World" message in a graphical user interface. This project serves as a basic template for getting started with Python GUI development using Tkinter.
Features

Clean, minimal GUI displaying a "Hello World" message

Modular code structure separating GUI logic from application entry point

Unit tests included for main functionality

Easy to extend and customize



Project Structure
tkinter-hello-world
├── src
│   ├── main.py        # Entry point of the application
│   ├── gui.py         # GUI components and configuration
│   └── __init__.py    # Marks the src directory as a package
├── tests
│   └── test_main.py   # Unit tests for main.py functionality
├── requirements.txt    # Project dependencies
├── .gitignore          # Files and directories to ignore by Git
└── README.md           # Project documentation
Requirements

Python 3.6 or higher
Tkinter (usually included with Python)

Installation
Clone the repository:

bash   git clone https://github.com/yourusername/tkinter-hello-world.git
   cd tkinter-hello-world

(Optional) Create a virtual environment:

bash   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

Install dependencies:

bash   pip install -r requirements.txt

Usage

To start the application, run:



bashpython src/main.py


This will open a window displaying the "Hello World" message.
Running Tests
To run the unit tests:
bashpython -m pytest tests/
Or if you're using unittest:
bashpython -m unittest discover tests
Customization
You can easily customize this application by modifying src/gui.py:

Change the message text
Adjust window size and title
Add buttons, labels, or other widgets
Modify colors and fonts
