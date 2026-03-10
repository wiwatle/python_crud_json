import json
import os

DB_FILE = "./database.json"

def init_db():
    """Ensure the JSON file exists and is an empty list."""
    if not os.path.exists(DB_FILE) or os.stat(DB_FILE).st_size == 0:
        with open(DB_FILE, "w") as f:
            json.dump([], f)

def read_db():
    with open(DB_FILE, "r") as f:
        return json.load(f)

def write_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

# --- CRUD Functions ---

def create_task(task_name):
    data = read_db()
    new_task = {
        "id": len(data) + 1,
        "task": task_name,
        "status": "Pending"
    }
    data.append(new_task)
    write_db(data)
    print(f"✅ Added: {task_name}")

def list_tasks():
    data = read_db()
    print("\n--- Current Tasks ---")
    for item in data:
        print(f"[{item['id']}] {item['task']} - {item['status']}")
    print("---------------------\n")

def update_task_status(task_id, new_status):
    data = read_db()
    for item in data:
        if item["id"] == task_id:
            item["status"] = new_status
            write_db(data)
            print(f"🔄 Updated Task {task_id} to {new_status}")
            return
    print("❌ Task not found.")

def delete_task(task_id):
    data = read_db()
    updated_data = [item for item in data if item["id"] != task_id]
    write_db(updated_data)
    print(f"🗑️ Deleted Task {task_id}")

# --- Execution ---
if __name__ == "__main__":
    init_db()
    
    # Example Workflow:
    create_task("Buy Coffee")
    create_task("Finish Python Project")
    list_tasks()
    
    update_task_status(1, "Completed")
    delete_task(2)
    
    list_tasks()