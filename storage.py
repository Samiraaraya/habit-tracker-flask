import json

def get_habits():
    try:
        with open("data.json", "r") as file:
            return json.load(file)
    except:
        return []
def save_habits(habits):
    with open("data.json", "w") as file:
        json.dump(habits, file, indent=4)

def add_habit(name):
    name = name.strip()  # Quita espacios al inicio y final

    if not name:
        return  # No agrega si está vacío

    habits = get_habits()

    # Evitar duplicados (ignorando mayúsculas/minúsculas)
    for habit in habits:
        if habit["name"].lower() == name.lower():
            return  # No agrega si ya existe

    new_id = max([habit["id"] for habit in habits], default=0) + 1

    new_habit = {
        "id": new_id,
        "name": name,
        "completed": False
    }

    habits.append(new_habit)
    save_habits(habits)
    
def toggle_habit(habit_id):
    habits = get_habits()

    for habit in habits:
        if habit["id"] == habit_id:
            habit["completed"] = not habit["completed"]
            break

    save_habits(habits)
    
def delete_habit(habit_id):
    habits = get_habits()

    habits = [habit for habit in habits if habit["id"] != habit_id]

    save_habits(habits)
    
def edit_habit(habit_id, new_name):
    habits = get_habits()

    for habit in habits:
        if habit["id"] == habit_id:
            habit["name"] = new_name
            break

    save_habits(habits)