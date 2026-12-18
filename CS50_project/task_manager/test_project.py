#-------This is a test file for project.py---------

import pytest
from project import add_task, edit_task, update_task_status, validate_task, get_completion_percentage
#from datetime import date, timedelta



def add_task_normal():
    tasks = []
    assert add_task(tasks, 1, "Task1", "High", "Work", None) == ({ "success" : True, "message" : "Task added successfully"}, 2 )
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "High"
    assert tasks[0]["category"] == "Work"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None
    
def add_task_ID_validation():
    tasks = [{
        "id" : 1,
        "title" : "Task1",
        "priority" : "Medium",
        "category" : "Personal",
        "due_date" : None,
        "status" : "To Do",
        "completed_date" : None
    }]
    assert add_task(tasks, 1, "Task1", "Medium", "Personal", None) == ({ "success" : False, "message" : "Duplicate Task ID"}, 1 )
    assert len(tasks) == 1

def add_task_ID_validation_2():
    tasks = []
    assert add_task(tasks, True, "", "Medium", "Personal", None) == ({ "success" : False, "message" : "Invalid Task ID"}, 1 )
    assert len(tasks) == 0

def add_task_title_validation():
    tasks = []
    assert add_task(tasks, 1, "", "Medium", "Personal", None) == ({ "success" : False, "message" : "Invalid Title"}, 1 )
    assert len(tasks) == 0

def add_task_title_validation_2():
    tasks = []
    assert add_task(tasks, 1, "   ", "Medium", "Personal", None) == ({ "success" : False, "message" : "Invalid Title"}, 1 )
    assert len(tasks) == 0

def add_task_Priority_validation():
    tasks = []
    assert add_task(tasks, 1, "Task1", "Medi", "Personal", None) == ({ "success" : False, "message" : "Invalid Priority"}, 1 )
    assert len(tasks) == 0

def add_task_category_validation_1():
    tasks = []
    assert add_task(tasks, 1, "Task1", "", "", None) == ({ "success" : True, "message" : "Task added successfully"}, 2 )
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def add_task_category_validation_2():
    tasks = []
    assert add_task(tasks, 1, "Task1", "", "sport", None) == ({ "success" : False, "message" : "Invalid Category"}, 1 )
    assert len(tasks) == 0

def add_task_due_date_validation():
    tasks = []
    assert add_task(tasks, 1, "Task1", "", "", "2027-04-16") == ({"success" : True, "message" : "Task added successfully"}, 2 )
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None   

def add_task_due_date_validation_2():
    tasks = []
    assert add_task(tasks, 1, "Task1", "", "", "2027/04/16") == ({ "success" : False, "message" : "Invalid Date"}, 1 )
    assert len(tasks) == 0


def edit_task_Normal():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : "Task2",
        "priority" : "Low",
        "category" : "Work",
        "due_date" : "2027-04-16",
          }
    assert edit_task(tasks, 1, changes) == { "success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task2" 
    assert tasks[0]["priority"] == "Low"
    assert tasks[0]["category"] == "Work"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_ID_validation():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : "Task1",
        "priority" : "Low",
        "category" : "Work",
        "due_date" : "2027-04-16",
          }
    assert edit_task(tasks, 2, changes) == { "success" : False, "message" : "Task not found"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_title_validation():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : " ",
        "priority" : "Low",
        "category" : "Work",
        "due_date" : "2027-04-16",
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Title can not be empty"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_priority_validation():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "priority" : "Risky"
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Invalid Priority"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_category_validation():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "category" : "sport"
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Invalid Category"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_due_date_validation():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "due_date" : "2027/04/16",
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Invalid Date"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_no_changes():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : "Task1",
        "priority" : "Medium",
        "category" : "Personal",
        "due_date" : None,
          }
    assert edit_task(tasks, 1, changes) == { "success" : True, "message" : "No changes were made"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_due_date_validation_2():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : "2027-04-16",
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "due_date" : None,
          }
    assert edit_task(tasks, 1, changes) == { "success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_title():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : "  Task2  "
          }
    assert edit_task(tasks, 1, changes) == { "success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task2" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def edit_task_title_validation2():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : None,
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "title" : 123
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Invalid Title"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None


def edit_task_due_date_validation_3():
    tasks = [{
            "id" : 1,
            "title" : "Task1",
            "priority" : "Medium",
            "category" : "Personal",
            "due_date" : "2027-04-16",
            "status" : "To Do",
            "completed_date" : None
        }]
    changes = {
        "due_date" : "2027-02-30",
          }
    assert edit_task(tasks, 1, changes) == { "success" : False, "message" : "Invalid Date"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def update_task_status_normal():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, "In Progress") == {"success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "In Progress"
    assert tasks[0]["completed_date"] == None

def update_task_status_ID_validation():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 2, "In Progress") == {"success" : False, "message" : "Task not found"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def update_task_status_Done_validation():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, "Done", "") == { "success" : False, "message" : "For 'Done' status, completed date can not be empty"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None 

def update_task_status_completed_validation():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : None,
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, "Done", "2026-12-04") == {"success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "Done"
    assert tasks[0]["completed_date"] == "2026-12-04" 

def update_task_status_completed_validation_2():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : None,
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, "Done", "2026/12/04") == { "success" : False, "message" : "Invalid Date"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == None
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None

def update_task_status_status_validation():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, " ") == {"success" : False, "message" : "Status can not be empty"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None 

def update_task_status_no_changes():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "To Do",
                "completed_date" : None
            }]
    assert update_task_status(tasks, 1, "To Do") == { "success" : True, "message" : "No changes were made"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "To Do"
    assert tasks[0]["completed_date"] == None 

def update_task_status_done_changes():
    tasks = [{
                "id" : 1,
                "title" : "Task1",
                "priority" : "Medium",
                "category" : "Personal",
                "due_date" : "2027-04-16",
                "status" : "Done",
                "completed_date" : "2027-04-16"
            }]
    assert update_task_status(tasks, 1, "In Progress") == { "success" : True, "message" : "Task updated successfully"}
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Task1" 
    assert tasks[0]["priority"] == "Medium"
    assert tasks[0]["category"] == "Personal"
    assert tasks[0]["due_date"] == "2027-04-16"
    assert tasks[0]["status"] == "In Progress"
    assert tasks[0]["completed_date"] == None 

def test_add_task():
    add_task_normal()
    add_task_ID_validation()
    add_task_ID_validation_2()
    add_task_title_validation()
    add_task_title_validation_2()
    add_task_Priority_validation()
    add_task_category_validation_1()
    add_task_category_validation_2()
    add_task_due_date_validation()
    add_task_due_date_validation_2()


def test_edit_task():
    edit_task_Normal()
    edit_task_ID_validation()
    edit_task_no_changes()
    edit_task_title()
    edit_task_title_validation()
    edit_task_title_validation2()
    edit_task_priority_validation()
    edit_task_category_validation()
    edit_task_due_date_validation()
    edit_task_due_date_validation_2()
    edit_task_due_date_validation_3()
    

def test_update_task_status():
    update_task_status_normal()
    update_task_status_ID_validation()
    update_task_status_no_changes()
    update_task_status_status_validation()
    update_task_status_Done_validation()
    update_task_status_done_changes()
    update_task_status_completed_validation()
    update_task_status_completed_validation_2()
   
def test_validate_task():
    valid_task = {
        "id" : 1,
        "title" : "Task1",
        "priority" : "Medium",
        "category" : "Personal",
        "due_date" : "2027-04-16",
        "status" : "Done",
        "completed_date" : "2026-12-12"        
    }
    
    assert validate_task(valid_task) is True

    invalid_task = {
        "id" : 2,
        "title" : " ",
        "priority" : "Medium",
        "category" : "Personal",
        "due_date" : "2027-04-16",
        "status" : "Done",
        "completed_date" : "2026-12-12" 
    }
    assert validate_task(invalid_task) is False

def test_completion_percentage():
    tasks = [{
                    "id" : 1,
                    "title" : "Task1",
                    "priority" : "Medium",
                    "category" : "Personal",
                    "due_date" : "2027-04-16",
                    "status" : "To Do",
                    "completed_date" : None
                },
             {
                    "id" : 2,
                    "title" : " ",
                    "priority" : "Medium",
                    "category" : "Personal",
                    "due_date" : "2027-04-16",
                    "status" : "Done",
                    "completed_date" : "2026-12-12" 
                }   
            ]
    assert get_completion_percentage(tasks) == 50
    tasks = []
    assert get_completion_percentage(tasks) == 0