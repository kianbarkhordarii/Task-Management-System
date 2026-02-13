🏢 Corporate Task Manager (Role-Based)
A high-level task management application built with Python, designed to handle complex workflows with a secure, hierarchical access system.

🌟 Overview
This system provides a structured environment for organizations to manage projects and tasks based on employee seniority. It uses a secure login system to grant specific permissions to different roles.

🔐 Permission Hierarchy
The application logic is divided into three distinct authority levels:

👑 CEO (Admin): Full system control. Has the power to create tasks, manage all users, change credentials, and promote staff members to new roles.

🥈 Manager: Operational leadership. Can create and oversee all tasks and manage the user list, but cannot promote or change the roles of other staff.

👤 Employee: Task execution. Can view the global task board and "claim" tasks that match their specific skills or availability.

✨ Key Features

Role-Based Access Control (RBAC): Dynamic dashboards that change based on who logs in.


Task Lifecycle Management: Full flow from task creation to assignment and completion.


Database Integration: Uses Excel (via Pandas) as a lightweight, portable database for easy data management.


Secure Authentication: User-specific login credentials to protect sensitive corporate data.

🛠️ Tech Stack

Language: Python 3.x 


Data Handling: Pandas & Openpyxl 


Storage: Microsoft Excel (.xlsx) 

🚀 Installation & Usage
Clone the Repository:

Bash
git clone https://github.com/kianbarkhordarii/Task-Management-System.git
Install Dependencies:

Bash
pip install pandas openpyxl
Run the App:

Bash
python task_manager.py
👨‍💻 Developer
Kian Barkhordari