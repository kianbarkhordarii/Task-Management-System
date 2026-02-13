import pandas as pd
from datetime import datetime
from openpyxl import Workbook
import os
import sys

EXCEL_FILE = "data.xlsx"

def initialize_excel():
    """Create the Excel database if it doesn't exist."""
    if os.path.exists(EXCEL_FILE):
        try:
            pd.read_excel(EXCEL_FILE, sheet_name="users", engine="openpyxl")
            return
        except:
            print("Database file is corrupted. Creating a new one...")

    wb = Workbook()
    ws_users = wb.active
    ws_users.title = "users"
    ws_users.append(["id", "username", "password", "role"])
    # Default accounts: username, password, role
    ws_users.append([1, "admin", "123", "ceo"])
    ws_users.append([2, "manager", "123", "manager"])
    ws_users.append([3, "user", "123", "employee"])

    ws_tasks = wb.create_sheet("tasks")
    ws_tasks.append(["id", "title", "description", "start_date", "end_date", "assignee_id"])

    wb.save(EXCEL_FILE)
    print("Database initialized successfully.")

def load_data():
    initialize_excel()
    users_df = pd.read_excel(EXCEL_FILE, sheet_name="users", engine="openpyxl")
    tasks_df = pd.read_excel(EXCEL_FILE, sheet_name="tasks", engine="openpyxl")
    return users_df, tasks_df

def save_data(users_df, tasks_df):
    with pd.ExcelWriter(EXCEL_FILE, engine="openpyxl") as writer:
        users_df.to_excel(writer, sheet_name="users", index=False)
        tasks_df.to_excel(writer, sheet_name="tasks", index=False)

# --- Authentication ---
def login(users_df):
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    user_match = users_df[(users_df["username"].astype(str).str.strip() == username) &
                          (users_df["password"].astype(str).str.strip() == password)]
    if not user_match.empty:
        role = str(user_match.iloc[0]["role"]).strip().lower()
        print(f"Login successful! Role: {role.upper()}")
        return {"id": user_match.iloc[0]["id"], "username": username, "role": role}
    else:
        print("Invalid username or password.")
        return None

# --- Task Management ---
def list_tasks(tasks_df, users_df):
    if tasks_df.empty:
        print("No tasks found.")
        return
    print("\n" + "="*50)
    for _, row in tasks_df.iterrows():
        assignee_id = row.get("assignee_id", None)
        assignee = users_df.loc[users_df["id"] == assignee_id, "username"].values[0] if assignee_id in users_df["id"].values else "Unassigned"
        print(f"[{row['id']}] {row['title']} | Assigned to: {assignee} | Start: {row['start_date']}")
    print("="*50)

def add_task(tasks_df, users_df):
    new_id = 1 if tasks_df.empty else tasks_df["id"].max() + 1
    title = input("Task Title: ").strip()
    desc = input("Description: ").strip()
    start = datetime.now().strftime("%Y-%m-%d %H:%M")
    new_task = {"id": new_id, "title": title, "description": desc, "start_date": start, "end_date": None, "assignee_id": None}
    tasks_df = pd.concat([tasks_df, pd.DataFrame([new_task])], ignore_index=True)
    save_data(users_df, tasks_df)
    print("Task added successfully.")
    return tasks_df

def claim_task(tasks_df, users_df, user):
    available_tasks = tasks_df[tasks_df["assignee_id"].isna()]
    if available_tasks.empty:
        print("No available tasks to claim.")
        return tasks_df
    
    print("\n--- Available Tasks ---")
    for _, row in available_tasks.iterrows():
        print(f"[{row['id']}] {row['title']}")
    
    task_id = input("Enter Task ID to claim: ").strip()
    if task_id.isdigit() and int(task_id) in available_tasks["id"].values:
        task_id = int(task_id)
        tasks_df.loc[tasks_df["id"] == task_id, "assignee_id"] = user["id"]
        save_data(users_df, tasks_df)
        print(f"Task {task_id} assigned to you.")
    else:
        print("Invalid Task ID.")
    return tasks_df

# --- User Management (CEO/Manager only) ---
def list_users(users_df):
    print("\n--- User List ---")
    for _, row in users_df.iterrows():
        print(f"ID: {row['id']} | {row['username']} ({row['role']})")

def change_password(users_df, tasks_df):
    username = input("Enter username to change password: ").strip()
    if username in users_df["username"].values:
        new_pass = input("New Password: ").strip()
        users_df.loc[users_df["username"] == username, "password"] = new_pass
        save_data(users_df, tasks_df)
        print("Password updated.")
    else:
        print("User not found.")
    return users_df

def promote_user(users_df, tasks_df):
    list_users(users_df)
    user_id = int(input("Enter User ID to promote: "))
    new_role = input("New Role (ceo/manager/employee): ").strip().lower()
    users_df.loc[users_df["id"] == user_id, "role"] = new_role
    save_data(users_df, tasks_df)
    print("Role updated.")
    return users_df

# --- Main Menus ---
def main():
    users_df, tasks_df = load_data()
    print("Welcome to Corporate Task Manager")
    user = login(users_df)
    if not user: return

    while True:
        role = user["role"]
        print(f"\n--- {role.upper()} Dashboard ---")
        
        if role == "ceo":
            print("1. List Tasks\t2. Add Task\n3. List Users\t4. Change Password\n5. Promote User\t0. Exit")
            choice = input("Select: ")
            if choice == "1": list_tasks(tasks_df, users_df)
            elif choice == "2": tasks_df = add_task(tasks_df, users_df)
            elif choice == "3": list_users(users_df)
            elif choice == "4": users_df = change_password(users_df, tasks_df)
            elif choice == "5": users_df = promote_user(users_df, tasks_df)
            elif choice == "0": break
            
        elif role == "manager":
            print("1. List Tasks\t2. Add Task\n3. List Users\t4. Change Password\n0. Exit")
            choice = input("Select: ")
            if choice == "1": list_tasks(tasks_df, users_df)
            elif choice == "2": tasks_df = add_task(tasks_df, users_df)
            elif choice == "3": list_users(users_df)
            elif choice == "4": users_df = change_password(users_df, tasks_df)
            elif choice == "0": break
            
        else: # Employee
            print("1. View Tasks\t2. Claim a Task\n0. Exit")
            choice = input("Select: ")
            if choice == "1": list_tasks(tasks_df, users_df)
            elif choice == "2": tasks_df = claim_task(tasks_df, users_df, user)
            elif choice == "0": break

if __name__ == "__main__":
    main()