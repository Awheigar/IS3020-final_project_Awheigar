import datetime
import os

# --- CONFIGURATION ---
DATA_FILE = "data/wins.csv"


# --- FILE FUNCTIONS (Stage 3 & 4) ---

def load_wins(file_name):
    """Read win records from a CSV file and return a list."""
    wins = []
    try:
        with open(file_name, "r") as win_file:
            first_line = True
            for line in win_file:
                if first_line:
                    first_line = False
                else:
                    parts = line.strip().split(",")
                    if len(parts) == 6:
                        try:
                            win = {
                                "id": int(parts[0]),
                                "title": parts[1],
                                "category": parts[2],
                                "date": parts[3],
                                "time": parts[4],
                                "notes": parts[5]
                            }
                            wins.append(win)
                        except ValueError:
                            print("One invalid win row was skipped.")
    except FileNotFoundError:
        # First-time user, start with an empty list
        print("No saved data found. Starting fresh.")
    return wins


def save_wins(file_name, wins):
    """Write all win records to a CSV file."""
    try:
        os.makedirs(os.path.dirname(file_name), exist_ok=True)
        with open(file_name, "w") as win_file:
            win_file.write("id,title,category,date,time,notes\n")
            for win in wins:
                safe_notes = win["notes"].replace(",", ";")
                row = str(win["id"]) + ","
                row = row + win["title"] + ","
                row = row + win["category"] + ","
                row = row + win["date"] + ","
                row = row + win["time"] + ","
                row = row + safe_notes + "\n"
                win_file.write(row)
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False


# --- CORE FUNCTIONS ---

def get_next_id(wins):
    """Find the next available ID by looking at the highest existing ID."""
    if len(wins) == 0:
        return 1
    return max(win["id"] for win in wins) + 1


def add_win(wins, title, category, notes):
    """Create one small win dictionary and add it to the list."""
    now = datetime.datetime.now()
    current_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%I:%M %p")

    new_win = {
        "id": get_next_id(wins),
        "title": title,
        "category": category,
        "date": current_date,
        "time": current_time,
        "notes": notes
    }
    wins.append(new_win)
    return new_win


def display_wins(wins):
    """Print all wins in a readable format."""
    if len(wins) == 0:
        print("\nNo wins recorded yet. Go get one!")
    else:
        for win in wins:
            print("-" * 40)
            print(f'ID: {win["id"]}')
            print(f'Title: {win["title"]}')
            print(f'Category: {win["category"]}')
            print(f'Date: {win["date"]}')
            print(f'Time: {win["time"]}')
            win_notes = win["notes"]
            if win_notes:
                print(f'Notes: {win_notes}')


def find_win(wins, win_id):
    """Return the win with the requested ID, or return None."""
    for win in wins:
        if win["id"] == win_id:
            return win
    return None


def edit_win(wins, win_id, new_title):
    """Modify the title of a specific win."""
    win = find_win(wins, win_id)
    if win is None:
        return False
    win["title"] = new_title
    return True


def delete_win(wins, win_id):
    """Delete a win by its ID."""
    win = find_win(wins, win_id)
    if win is None:
        return False
    wins.remove(win)
    return True


def view_statistics(wins):
    """Display total wins and breakdown by category."""
    if len(wins) == 0:
        print("\nNo data to analyze yet.")
        return

    total = len(wins)
    print(f"\nTotal Small Wins Recorded: {total}")

    category_counts = {}
    for win in wins:
        cat = win["category"]
        if cat in category_counts:
            category_counts[cat] += 1
        else:
            category_counts[cat] = 1

    print("\nBreakdown by Category:")
    for cat, count in category_counts.items():
        print(f"  - {cat}: {count}")


# --- MAIN MENU ---

def main():
    # LOAD DATA ON STARTUP
    wins = load_wins(DATA_FILE)

    while True:
        print("\n==============================")
        print("     CBG SMALL WINS TRACKER")
        print("==============================")
        print("1. Add a Small Win")
        print("2. View All Wins")