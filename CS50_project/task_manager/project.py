# ------CS50 final project for python--------------

#------imports------

import json
from datetime import date, timedelta


#------constants------

PRIORITIES = ("High", "Medium","Low")
CATEGORIES = ("Personal", "Work")
STATUSES = ("To Do", "In Progress", "Done")

#-----main function-----

def main():
    try:
        data = load_tasks()
    except json.JSONDecodeError:
        print("Error: The task file (tasks.json) is corrupted or contains invalid JSON.")
        return
    except ValueError:
        print("Error: The task file (tasks.json) has an invalid data structure. Please check the file.")
        return
    except OSError:
        print("Error: Unable to access tasks.json. Please check file permission or disk space.")
        return

    next_id = data["next_id"]

    tasks = data["tasks"]
    while True:
        print("\n================================")
        print("\n       SMART TASK MANAGER")
        print("\n================================")
        print("\n")
        print("1. Add New Task")
        print("2. View Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Update Task Status")
        print("6. View Statistics")
        print("7. Weekly Report")
        print("8. Smart Task Suggestions")
        print("\n9. Exit")
        print("================================")

        try:
            user_choice = int(input("Choose an option: "))
        except ValueError:
            print("Invalid Choice")
            continue

        if user_choice == 9:
            print("Thank you for using Smart Task Manager!")
            break
        elif user_choice == 1:
            next_id = add_task_ui(tasks, next_id)
        elif user_choice == 2:
            view_tasks_ui(tasks)
        elif user_choice == 3:
            edit_task_ui(tasks, next_id)
        elif user_choice == 4:
            delete_task_ui(tasks, next_id)
        elif user_choice == 5:
            update_task_status_ui(tasks, next_id)
        elif user_choice == 6:
            view_statistics_ui(tasks)
        elif user_choice == 7:
            view_weekly_report_ui(tasks)
        elif user_choice == 8:
            view_smart_suggestions_ui(tasks)
        else:
            print("Invalid Choice")

        
       
#-----loading data-----

def load_tasks():
    try:
        with open("tasks.json","r") as file:
            data = json.load(file)
            if isinstance(data, dict):
                if all(key in data for key in ["next_id", "tasks"]):
                    if isinstance(data["next_id"], int) and not isinstance(data["next_id"], bool) and data["next_id"] >0 and isinstance(data["tasks"], list) :
                        tasks = data["tasks"]
                        for task in tasks:
                            if not validate_task(task):
                                raise ValueError("Invalid data structure")
                        task_ids = []
                        for task in tasks:
                            task_ids.append(task["id"])
                        task_set = set(task_ids)
                        if len(task_set) != len(task_ids):
                            raise ValueError("Duplicated IDs")
                        if len(task_set) > 0:
                            if data["next_id"] <= max(task_set):
                                raise ValueError("Invalid next_id")
                        return data
            raise ValueError("Invalid data structure")
    except FileNotFoundError:
        with open("tasks.json", "w") as file:
            data = {
                "next_id" : 1,
                "tasks" : []
            }
            json.dump(data, file)
            return data
    #except json.JSONDecodeError:
    #    raise 

def validate_task(task):
    if not isinstance(task, dict):
        return False
    if not all(key in task for key in ["id", "title", "priority", "category", "due_date", "status", "completed_date"]):
        return False
    if not (isinstance(task["id"], int) and not isinstance(task["id"], bool) and task["id"] >0):
        return False
    if not (isinstance(task["title"], str) and task["title"].strip() != ""):
        return False
    if not(isinstance(task["priority"], str) and task["priority"] in PRIORITIES):
        return False
    if not(isinstance(task["category"], str) and task["category"] in CATEGORIES):
        return False    
    if not(isinstance(task["status"], str) and task["status"] in STATUSES):
        return False
    if task["due_date"] is not None:
        if not isinstance(task["due_date"], str):
            return False
        try:
            parsed_date = date.fromisoformat(task["due_date"])
            if parsed_date.isoformat() != task["due_date"]:
                return False
        except ValueError:
            return False
    if task["status"] == "Done" and task["completed_date"] is None:
        return False
    if task["status"] != "Done" and task["completed_date"] is not None:
        return False
    if task["completed_date"] is not None:
        if not isinstance(task["completed_date"], str):
            return False
        try:
            parsed_date = date.fromisoformat(task["completed_date"])
            if parsed_date.isoformat() != task["completed_date"]:
                return False
            if parsed_date > date.today():
                return False
        except ValueError:
            return False
    return True

def save_tasks(tasks, next_id):
    try:
        with open("tasks.json", "w") as file:
            data = {
                "next_id" : next_id,
                "tasks" : tasks
            }
            json.dump(data, file)
            return True
    except OSError:
        return False

#-----functions for task management-----

#---add a new task----------

def add_task(tasks, next_id, title, priority, category, due_date):

    #ID validation
    if not (isinstance(next_id, int) and not isinstance(next_id, bool) and next_id >0):
            return { "success" : False, "message" : "Invalid Task ID"}, next_id
    if any(task["id"] == next_id for task in tasks):
        return { "success" : False, "message" : "Duplicate Task ID"}, next_id
    
    #title validation
    if not isinstance(title, str) or not title.strip():
        return { "success" : False, "message" : "Invalid Title"}, next_id 
    title = title.strip()
            
    #priority validation
    if priority is None:
        priority = "Medium"
    elif isinstance(priority, str):
        priority = priority.strip().title()
        if priority == "":
            priority = "Medium"
        elif  priority not in PRIORITIES: 
            return { "success" : False, "message" : "Invalid Priority"}, next_id
    else:
        return { "success" : False, "message" : "Invalid Priority"}, next_id

    #category validation
    if category is None:
        category = "Personal"
    elif isinstance(category, str):
        category = category.strip().title()
        if category == "":
            category = "Personal"
        elif  category not in CATEGORIES: 
            return { "success" : False, "message" : "Invalid Category"}, next_id
    else:
        return { "success" : False, "message" : "Invalid Category"}, next_id

    #due_date validation
    if isinstance(due_date, str):
        due_date = due_date.strip()
        if due_date == "":
            due_date = None
        else:
            try:
                parsed_date = date.fromisoformat(due_date)
                if parsed_date.isoformat() != due_date:
                    return { "success" : False, "message" : "Invalid Date"}, next_id
            except ValueError:
                return { "success" : False, "message" : "Invalid Date"}, next_id
    elif due_date is not None:
        return { "success" : False, "message" : "Invalid Date"}, next_id           

    task = {
        "id" : next_id,
        "title" : title,
        "priority" : priority,
        "category" : category,
        "due_date" : due_date,
        "status" : "To Do",
        "completed_date" : None
    }
    tasks.append(task)
    next_id += 1
    return { "success" : True, "message" : "Task added successfully"}, next_id

#-------edit a task-------

def edit_task(tasks, task_id, changes):
    found = False
    changed = False
    validated_changes = {}

    #finding the task

    for task in tasks:
        if task_id == task["id"]:
            found = True
            break
    if not found :
        return { "success" : False, "message" : "Task not found"}
    
    #edit title

    if "title" in changes:
        if isinstance(changes["title"], str):
            title = changes["title"].strip()
            if title == "":
                return { "success" : False, "message" : "Title can not be empty"}
            if task["title"] != title:
                validated_changes["title"] = title
                changed = True
        else:
            return { "success" : False, "message" : "Invalid Title"}
        
    #edit priority
        
    if "priority" in changes:
        if isinstance(changes["priority"], str):
            priority = changes["priority"].strip().title()
            if priority == "":
                priority = "Medium"
            elif  priority not in PRIORITIES: 
                return { "success" : False, "message" : "Invalid Priority"}
            if task["priority"] != priority:
                validated_changes["priority"] = priority
                changed = True
        else:
            return { "success" : False, "message" : "Invalid Priority"}

    #edit category
        
    if "category" in changes:
        if isinstance(changes["category"], str):
            category = changes["category"].strip().title()
            if category == "":
                category = "Personal"
            elif  category not in CATEGORIES: 
                return { "success" : False, "message" : "Invalid Category"}
            if task["category"] != category:
                validated_changes["category"] = category
                changed = True
        else:
            return { "success" : False, "message" : "Invalid Category"}


    #edit_due_date validation
    if "due_date" in changes:
        due_date = changes["due_date"]
        if due_date is None:
            pass
        elif isinstance(due_date, str):
            due_date = due_date.strip()
            if due_date == "":
                due_date = None
            else:
                try:
                    parsed_date = date.fromisoformat(due_date)
                    if parsed_date.isoformat() != due_date:
                        return { "success" : False, "message" : "Invalid Date"}
                except ValueError:
                    return { "success" : False, "message" : "Invalid Date"}
        else:
            return { "success" : False, "message" : "Invalid Date"}
        
        if task["due_date"] != due_date:
            validated_changes["due_date"] = due_date
            changed = True
  
    if changed:
        for key,value in validated_changes.items():
            task[key] = value
        return { "success" : True, "message" : "Task updated successfully"}
    else:
        return { "success" : True, "message" : "No changes were made"}


#-------delete a task-----------
def delete_task(tasks, task_id):
    for task in tasks:
        if task_id == task["id"]:
            tasks.remove(task)
            return { "success" : True, "message" : "Task was deleted"}
        
    return { "success" : False, "message" : "Task not found"}

   
#-----------update a task status----------

def update_task_status(tasks, task_id, new_status, completed_date=None):
    found = False
    changed = False
    validated_changes = {}

    #find the task

    for task in tasks:
        if task_id == task["id"]:
            found = True
            break
    if not found :
        return { "success" : False, "message" : "Task not found"}

    #new_status validation

    if isinstance(new_status, str):
        new_status = new_status.strip()
        if new_status == "":
            return { "success" : False, "message" : "Status can not be empty"}
        elif new_status not in STATUSES:
            return { "success" : False, "message" : "Invalid Status"}
        elif task["status"] != new_status:
            validated_changes["status"] = new_status
            changed = True   
    else:
        return { "success" : False, "message" : "Invalid Status"} 

    #completed_date validation

    if new_status == "Done":
        if task["status"] == "Done":
            completed_date = task["completed_date"]
        else:    
            if isinstance(completed_date, str):
                completed_date = completed_date.strip()
                if completed_date == "" :
                    return { "success" : False, "message" : "For 'Done' status, completed date can not be empty"}
                try:
                    parsed_date = date.fromisoformat(completed_date)
                    if parsed_date.isoformat() != completed_date or parsed_date > date.today():
                         return { "success" : False, "message" : "Invalid Date"}
                except ValueError:
                    return { "success" : False, "message" : "Invalid Date"}  
            else:
                return { "success" : False, "message" : "Invalid Date"}
    else:
        completed_date = None
    if task["completed_date"] != completed_date:
        validated_changes["completed_date"] = completed_date
        changed = True     

    if changed:
        for key, value in validated_changes.items():
            task[key] = value
        return { "success" : True, "message" : "Task updated successfully"}
    else:
        return { "success" : True, "message" : "No changes were made"}


#------functions for displaying and filtering tasks------------

#---------get today task-------------

def get_today_tasks(tasks, today):
    today_tasks = []
    for task in tasks:
        if task["due_date"] == today.isoformat() and task["status"] != "Done":
            today_tasks.append(task)
    return today_tasks        

#---------get upcoming task-------------

def get_upcoming_tasks(tasks, today):
    upcoming_tasks = []
    for task in tasks:
        if task["due_date"] is not None and task["due_date"] > today.isoformat() and task["status"] != "Done":
            upcoming_tasks.append(task)
    return upcoming_tasks

#---------get tasks without due date-------------
#     
def get_tasks_without_due_date(tasks):
    tasks_without_due_date = []
    for task in tasks:
        if task["due_date"] is None and task["status"] != "Done":
            tasks_without_due_date.append(task)
    return tasks_without_due_date

#---------get overdue task-------------

def get_overdue_tasks(tasks, today):
    overdue_tasks = []
    for task in tasks:
        if task["due_date"] is not None and task["due_date"] < today.isoformat() and task["status"] != "Done":
            overdue_tasks.append(task)
    return overdue_tasks

#---------get tasks by category-------------

def get_tasks_by_category(tasks, category):
    category_tasks = []
    for task in tasks:
        if task["category"] == category:
            category_tasks.append(task)
    return category_tasks        

#---------get tasks by priority-------------

def get_tasks_by_priority(tasks, priority):
    priority_tasks = []
    for task in tasks:
        if task["priority"] == priority:
            priority_tasks.append(task)
    return priority_tasks  

#---------sort tasks-------------

def sort_tasks(tasks):
    priority_order ={
        "High" : 1,
        "Medium" : 2,
        "Low" : 3
    }
    sorted_tasks = sorted(tasks, key=lambda task : (
        task["due_date"] if task["due_date"] is not None else "9999-12-31",
        priority_order[task["priority"]])
        )
    return sorted_tasks

#-------- displaying tasks---------------

def display_tasks(tasks, title):
    if len(tasks)==0:
        print("No tasks available")
        return 
    print(f"======{title}======")
    for task in tasks:
        due_date = task["due_date"] if task["due_date"] is not None else "Not set"
        completed_date = task["completed_date"] if task["completed_date"] is not None else "Not set"

        print(f"ID: {task['id']} | Title: {task['title']} | Priority: {task['priority']} | Category: {task['category']} |"
              f" Due Date: {due_date} | Status: {task['status']} | Completed Date: {completed_date} ")


#----------functions for task statistics----------


def get_total_tasks(tasks):
    return len(tasks)

def get_completed_tasks(tasks):
    count = 0
    for task in tasks:
        if task["status"] == "Done":
            count += 1
    return count

def get_remaining_tasks(tasks):
    count = 0
    for task in tasks:
        if task["status"] != "Done":
            count +=1
    return count

def get_completion_percentage(tasks):
    try:
        return (get_completed_tasks(tasks) / get_total_tasks(tasks)) * 100
    except ZeroDivisionError:
        return 0

#----------reports--------------------

#-----weekly report----------

def get_weekly_report(tasks, today):
    weekly_tasks = []
    from_date = today - timedelta(days=6)
    for task in tasks:
        if task["status"] == "Done":
            if task["completed_date"] is None:
                continue
            try:
                completed_date = date.fromisoformat(task["completed_date"])
            except (ValueError, TypeError):
                continue
            if from_date <= completed_date <= today:
                weekly_tasks.append(task)
    return len(weekly_tasks), weekly_tasks        

#--------smart features------

def get_smart_suggestions(tasks, today):
    suggestion = []
    sorted_overdue_tasks = sort_tasks(get_overdue_tasks(tasks, today))
    sorted_upcoming_tasks = sort_tasks(get_upcoming_tasks(tasks, today))
    sorted_tasks_without_due_date = sort_tasks(get_tasks_without_due_date(tasks))
    for task in sorted_overdue_tasks:
        suggestion.append(task)
        if len(suggestion) == 3:
            break
    if len(suggestion) < 3 :
        for task in sorted_upcoming_tasks:
            suggestion.append(task)
            if len(suggestion) == 3:
                break
    if len(suggestion) < 3 :
        for task in sorted_tasks_without_due_date :
            suggestion.append(task)
            if len(suggestion) == 3:
                break
    return suggestion
    


        


    



#----ui functions----

#-----ui for adding a new task-----

def add_task_ui(tasks, next_id):
    while True:
        title = input("Enter the title of a task: ")
        if title.strip():
            break
        else:
            print("Title can not be empty")

    while True:
        priority = input("Enter the task priority (High, Medium, Low), or press Enter to skip: ").strip().title()
        if priority == "" or priority in PRIORITIES:
            break
        else:
            print("Invalid priority")
    while True:
        category = input("Enter the task category (Personal, Work), or press Enter to skip: ").strip().title()
        if category == "" or category in CATEGORIES:
            break
        else:
            print("Invalid category")
    while True:
        due_date = input("Enter a due date (YYYY-MM-DD), or press Enter to skip: ")
        due_date = due_date.strip()
        if due_date == "":
            break
        try:
            parsed_date = date.fromisoformat(due_date)
            if parsed_date.isoformat() == due_date:
                break
            print("Invalid date. Use YYYY-MM-DD. ")          
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD. ")
    result, next_id = add_task(tasks, next_id, title, priority, category, due_date)
    print(result["message"])
    if result["success"]:
        save_result = save_tasks(tasks, next_id)
        if save_result:
            print("Task saved successfully")
        else:
           print("Task was added in memory but could not be saved to the file") 
    return next_id


#-----ui for editing a task-----

def edit_task_ui(tasks, next_id):
    if len(tasks)==0:
        print("No tasks available")
        return None

    display_tasks(tasks, "All Tasks")
    while True:
        try:
            user_id = int(input("Enter the ID of the task you want to edit: "))
            if user_id <=0:
                print("ID must be a positive number")
                continue
            found = False
            for task in tasks:
                if task['id']==user_id:
                    found = True
                    break
            if found:    
                break
            else:
                print("ID not found")
        except ValueError:
            print("Invalid input")
    print("\n======Task Details======")
    print(f"ID : {task['id']}")
    print(f"Title : {task['title']}")
    print(f"Priority : {task['priority']}")
    print(f"Category : {task['category']}")
    print(f"Due Date : {task['due_date']}")
    print(f"Status : {task['status']}")
        
    changes = {}
    while True:
        print("======Edit Task======")
        print("1. Edit Title")
        print("2. Edit Priority")
        print("3. Edit Category")
        print("4. Edit Due Date")
        print("5. Finish Editing")
        try:
            user_choice = int(input("Choose an option: "))
            if user_choice == 5:
                break
            elif user_choice == 1:
                print("Editing Title")
                while True:
                    new_title = input("Enter the new title: ")
                    if new_title.strip():
                        changes["title"] = new_title.strip()
                        break
                    else:
                        print("Title can not be empty")
                while True:
                    answer = input("Do you want to continue editing this task? (Y/N): ").strip().upper()
                    if answer == "Y":
                        break
                    elif answer == "N":
                        user_choice = 5
                        break
                    else:
                        print("Please enter Y or N")
                if user_choice == 5:
                    break 
            elif user_choice == 2:
                print("Editing Priority")
                while True:
                    new_priority = input("Enter the new priority (High, Medium, Low), or press Enter to set 'Medium': ").strip().title()
                    if new_priority == "" or new_priority in PRIORITIES:
                        changes["priority"] = new_priority
                        break
                    else:
                        print("Invalid priority")
                while True:
                    answer = input("Do you want to continue editing this task? (Y/N): ").strip().upper()
                    if answer == "Y":
                        break
                    elif answer == "N":
                        user_choice = 5
                        break
                    else:
                        print("Please enter Y or N")
                if user_choice == 5:
                    break 

            elif user_choice == 3:
                print("Editing Category")
                while True:
                    new_category = input("Enter the new category (Personal, Work), or press Enter to set 'Personal': ").strip().title()
                    if new_category == "" or new_category in CATEGORIES:
                        changes["category"] = new_category
                        break
                    else:
                        print("Invalid category")
                while True:
                    answer = input("Do you want to continue editing this task? (Y/N): ").strip().upper()
                    if answer == "Y":
                        break
                    elif answer == "N":
                        user_choice = 5
                        break
                    else:
                        print("Please enter Y or N")
                if user_choice == 5:
                    break            
            elif user_choice == 4:
                print("Editing Due Date")
                while True:
                    new_due_date = input("Enter the new due date (YYYY-MM-DD), or press Enter to clear: ")
                    if new_due_date.strip() == "":
                        changes["due_date"] = None
                        break
                    try:
                        parsed_date = date.fromisoformat(new_due_date.strip())
                        if parsed_date.isoformat() == new_due_date.strip():
                            changes["due_date"] = new_due_date
                            break
                        print("Invalid date. Use YYYY-MM-DD")
                    except ValueError:
                        print("Invalid date. Use YYYY-MM-DD")   
                while True:
                    answer = input("Do you want to continue editing this task? (Y/N): ").strip().upper()
                    if answer == "Y":
                        break
                    elif answer == "N":
                        user_choice = 5
                        break
                    else:
                        print("Please enter Y or N")
                if user_choice == 5:
                    break        
            else:
                print("Invalid Choice")
        except ValueError:
            print("Invalid Choice")
    if len(changes) != 0:
        while True:
            answer = input("Are you sure you want to save these changes? (Y/N): ").strip().upper()
            if answer == "Y":
                result = edit_task(tasks, user_id, changes)
                print(result["message"])
                if result["success"] and result["message"] == "Task updated successfully":
                    save_result = save_tasks(tasks, next_id)
                    if save_result:
                        print("Task saved successfully")
                    else:
                        print("Task was updated in memory, but could not be saved to the file")
                break
            elif answer == "N":
                print("Editing cancelled. No changes were saved.")
                break
            else:
                print("Please enter Y or N")     
    else:
        print("No changes were made") 


#-----------ui for deleting a task------------------   

def delete_task_ui(tasks, next_id):
    if len(tasks)==0:
        print("No tasks available")
        return None
    display_tasks(tasks, "All Tasks")
    while True:
        try:
            user_id = int(input("Enter the ID of the task you want to delete: "))
            if user_id <=0:
                print("ID must be a positive number")
                continue
            found = False
            for task in tasks:
                if task['id'] == user_id:
                    found = True
                    break
            if found:    
                break
            else:
                print("ID not found")
        except ValueError:
            print("Invalid input")
    print("\n======Task Details======")
    print(f"ID : {task['id']}")
    print(f"Title : {task['title']}")
    print(f"Priority : {task['priority']}")
    print(f"Category : {task['category']}")
    print(f"Due Date : {task['due_date']}")
    print(f"Status : {task['status']}")
    while True:
        answer = input("Are you sure you want to permanently delete this task (Y/N)?: ").strip().upper()
        if answer == 'Y':
            result = delete_task(tasks, user_id)
            print(result["message"])
            if result["success"]:
                save_result = save_tasks(tasks, next_id)
                if save_result:
                    print("Task saved successfully")
                else:
                    print("Task was deleted from memory but could not be saved to the file")
            break        
        elif answer == 'N':
            print("Deletion cancelled")
            break
        else:
            print("Invalid input. Please enter Y or N: ")

#-----------ui for updating a task status-------------
        
def update_task_status_ui(tasks, next_id):
    if len(tasks)==0:
        print("No tasks available")
        return None
    display_tasks(tasks, "All Tasks")
    while True:
        try:
            user_id = int(input("Enter the ID of the task you want to update: "))
            if user_id <=0:
                print("ID must be a positive number")
                continue
            found = False
            for task in tasks:
                if task['id']==user_id:
                    found = True
                    break
            if found:    
                break
            else:
                print("ID not found")
        except ValueError:
            print("Invalid input")
    print("\n======Task Details======")
    print(f"ID : {task['id']}")
    print(f"Title : {task['title']}")
    print(f"Priority : {task['priority']}")
    print(f"Category : {task['category']}")
    print(f"Due Date : {task['due_date']}")
    print(f"Status : {task['status']}")
    while True:
        new_status = input("Enter the new status (To Do, In Progress, Done): ").strip()
        if new_status in STATUSES:
            break
        print("Invalid status. Please try again")
    completed_date = None
    if new_status == "Done" and task["status"] != "Done" :
        while True:
            completed_date = input("Enter completed date (YYYY-MM-DD): ").strip()
            try:
                parsed_date = date.fromisoformat(completed_date)
                if parsed_date.isoformat() == completed_date and parsed_date <= date.today():
                    break
                print("Invalid date. Use YYYY-MM-DD and do not enter a future date")
            except ValueError:
                print("Invalid date. Use YYYY-MM-DD")
    result = update_task_status(tasks, user_id, new_status, completed_date)
    print(result["message"])
    if result["success"] and result["message"] == "Task updated successfully":
        save_result = save_tasks(tasks, next_id)
        if save_result:
            print("Task saved successfully")
        else:
            print("Task was updated in memory, but could not be saved to the file")
           

    
    
#---------ui for filtering tasks---------------    
    
def view_tasks_ui(tasks):
    display_tasks(sorted(tasks, key=lambda task: task["id"]), "All Tasks")
    while True :  
        answer = input("Do you want to filter the list (Y/N): ").strip().upper()
        if answer == 'Y':
            while True:
                print("======Select a Filter======")
                print("1. Today Tasks")
                print("2. Upcoming Tasks")
                print("3. Tasks Without Due Date")
                print("4. Overdue Tasks")
                print("5. Get Tasks By Priority")
                print("6. Get Tasks By Category")
                print("7. Finish Filtering")
                try:
                    user_choice = int(input("Choose an option: "))
                    if user_choice == 7:
                        return
                    elif user_choice == 1:
                        filtered_tasks = get_today_tasks(tasks, date.today())
                        filtered_tasks = sort_tasks(filtered_tasks)
                        display_tasks(filtered_tasks, "Today's Tasks")
                    elif user_choice == 2:
                        filtered_tasks = get_upcoming_tasks(tasks, date.today())
                        filtered_tasks = sort_tasks(filtered_tasks)
                        display_tasks(filtered_tasks, "Upcoming Tasks")
                    elif user_choice == 3:
                        filtered_tasks = get_tasks_without_due_date(tasks)
                        filtered_tasks = sort_tasks(filtered_tasks)
                        display_tasks(filtered_tasks, "Tasks Without Due Date")
                    elif user_choice == 4:
                        filtered_tasks = get_overdue_tasks(tasks, date.today())
                        filtered_tasks = sort_tasks(filtered_tasks)
                        display_tasks(filtered_tasks, "Overdue Tasks")
                    elif user_choice == 5:
                        while True:
                            priority = input("Enter a priority (High, Medium, Low): ").strip().title()
                            if priority != "" and priority in PRIORITIES:
                                filtered_tasks = get_tasks_by_priority(tasks, priority)
                                filtered_tasks = sort_tasks(filtered_tasks)
                                display_tasks(filtered_tasks, f"Tasks with {priority} priority")
                                break
                            else:
                                print("Invalid Priority. Please try again")
                    elif user_choice == 6:
                        while True:
                            category = input("Enter a category (Personal, Work): ").strip().title()
                            if category != "" and category in CATEGORIES:
                                filtered_tasks = get_tasks_by_category(tasks, category)
                                filtered_tasks = sort_tasks(filtered_tasks)
                                display_tasks(filtered_tasks, f"Tasks with {category} category")
                                break
                            else:
                               print("Invalid Category. Please try again")         
                    else:
                        print("Invalid Choice")
                except ValueError:
                    print("Invalid Choice")
        elif answer == 'N':
            print("Filtering cancelled")
            break
        else:
            print("Invalid input. Please enter Y or N: ")


#------------ui for viewing statistics---------

def view_statistics_ui(tasks):

    total_tasks = get_total_tasks(tasks)
    completed_tasks = get_completed_tasks(tasks)
    remaining_tasks = get_remaining_tasks(tasks)
    completion_percentage = get_completion_percentage(tasks)
    filled = int ((completion_percentage * 25)/ 100)
    empty = 25 - filled

    print("\n ===========Task Statistics=========")
    print(f" Total Tasks : {total_tasks}")
    print(f" Completed Tasks : {completed_tasks}")
    print(f" Remaining Tasks : {remaining_tasks}")
    print(f" Task Completion Percentage : {completion_percentage:.1f}%")
    print(" Progress: " + filled * "\u2588" + empty * "\u2591")
    print(" ===================================")
    

#------------ui for viewing weekly report---------

def view_weekly_report_ui(tasks):
    count, weekly_tasks = get_weekly_report(tasks, date.today())
    weekly_tasks_personal = []
    weekly_tasks_work = []
    for task in weekly_tasks:
        if task["category"] == "Personal":
            weekly_tasks_personal.append(task)
        else:
            weekly_tasks_work.append(task)

    print("\n ============ Weekly Report ===========")
    print(f"{count} tasks were completed in recent 7 days")
    print("======== Personal =======")
    display_tasks(weekly_tasks_personal, f"{len(weekly_tasks_personal)} Tasks")
    print("========= Work ==========")
    display_tasks(weekly_tasks_work, f"{len(weekly_tasks_work)} Tasks")
    print("=========================")

#----------ui for smart suggestion----------

def view_smart_suggestions_ui(tasks):
    suggestions = get_smart_suggestions(tasks, date.today())
    if len(suggestions) == 0:
        print("No smart suggestions available")
    else:
        display_tasks(suggestions, "Suggested Tasks")


if __name__ == "__main__":
    main()




