# IS 3020 Final Project

## Student and Project Information

- Student name: Andy Wheigar    
- GitHub username: Awheigar
- Project title: CBG Small Wins Tracker

- Application purpose:
 The CBG Small Wins Tracker is a command-line Python application that helps users record and manage daily accomplishments. The goal is to encourage consistency by tracking small wins that build positive habits over time. Users can add, search, edit, delete, view, and save their accomplishments for future reference.
## How to Run the Application

Explain the required Python version, required files, and the exact steps for starting the application in PyCharm.

## How to Run the Application

### Required Python Version
Python 3.12 or newer is recommended.

### Required Files
- `main.py`
- `README.md`
- `AI_USAGE.md`
- `data/wins.csv` (created automatically after saving data)

### Running the Program in PyCharm
1. Open the project in PyCharm.
2. Open `main.py`.
3. Click the green **Run** button or press **Shift + F10**.
4. The application menu will appear in the Run window.
5. Enter a number from **1–8** to use the desired feature.

---

## Major Features

The CBG Small Wins Tracker allows users to:

- Add a new small win with a title, category, and optional notes.
- Automatically record the current date and time.
- View all recorded wins.
- Search wins by title or category.
- Edit an existing win.
- Delete a win.
- View statistics showing the total number of wins and category totals.
- Save all recorded wins to a CSV file for future use.

---

## Python Concepts Used

This application demonstrates the following Python concepts:

- **Functions:** Separate functions are used for adding, displaying, searching, editing, deleting, saving, loading, and viewing statistics.
- **Collections:** A list of dictionaries stores each recorded win during program execution.
- **Conditionals:** `if`, `elif`, and `else` statements process menu selections and validate user input.
- **Loops:** `while` loops keep the application running until the user exits, while `for` loops display and search through recorded wins.
- **File Persistence:** Win records are saved to and loaded from a CSV file so information can be reused between program sessions.
- **Exception Handling:** `try` and `except` blocks prevent the program from crashing when invalid input or file errors occur.

---

## Data Files

### wins.csv

The application stores user data inside the `data/wins.csv` file.

Each record contains the following fields:

- ID
- Title
- Category
- Date
- Time
- Notes

The file is automatically created when the user selects **Save Data** from the main menu.

---

## Testing Summary

The application was tested using the following scenarios:

- Adding multiple wins.
- Viewing all saved wins.
- Searching by title and category.
- Editing an existing win.
- Deleting a recorded win.
- Viewing statistics after adding multiple wins.
- Saving data successfully to a CSV file.
- Entering invalid menu choices.
- Entering invalid IDs during edit and delete operations.
- Running the application with no existing data.

All major features performed successfully during testing.

---

## AI Use

The development of this application was assisted by ChatGPT. AI was used to help identify and fix two bugs (missing title key, undefined get_next_id function) and to explain PyCharm warnings