import click, pytest, sys
from flask.cli import with_appcontext, AppGroup
from datetime import *

from App.database import db, get_migrate
from App.models import (User, Schedule, Staff, Shift, Admin)
from App.main import create_app
from App.controllers import ( create_user, get_all_users_json, get_all_users, initialize )


# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    gary = Staff(username='Gary', password='garypass')
    james = Staff(username='James', password='jamespass')
    mary = Staff(username='Mary', password='marypass')

    harry = Admin(username='Harry', password='harrypass')

    shift1 = Shift(startTime=time(9, 15), endTime=time(13,15))
    shift2 = Shift(startTime=time(13, 30), endTime=time(17,30))

    db.session.add_all([gary, james, mary, harry, shift1, shift2])
    db.session.commit()
    print('Database intialized!')

@app.cli.command("display", help = "Lets a user see all elements in the database")
def display():
    users = User.query.all()
    print(users)
    staff = Staff.query.all()
    print(staff)
    shifts = Shift.query.all()
    print(shifts)
    admins = Admin.query.all()
    print(admins)

@app.cli.command("schedule_shift", help = "Lets an admin schedule shifts to staff in the database")
def schedule_shift():
    staff = Staff.query.all()
    print(staff)
    staff_id = input("Enter the id of the staff member you want to schedule for: ")
    shifts = Shift.query.all()
    print(shifts)
    shift_id = input("Enter the id of the shift you want to schedule: ")
    admins = Admin.query.all()
    print(admins)
    admin_id = input("Enter the id of the administrator scheduling this shift: ")

    staff_member = Staff.query.get(staff_id)
    shift = Shift.query.get(shift_id)
    admin = Admin.query.get(admin_id)

    date_str = input("Enter the date you want to schedule the shift for (DD/MM/YYYY): ")
    date = datetime.strptime(date_str, "%d/%m/%Y").date()

    if staff_member and admin and shift:
        admin.schedule_shift(staff_member, shift, date)
        print(f"Staff {staff_id}'s schedule has been updated!")
    else:
        print(f"Invalid shift, admin or staff id!")

@app.cli.command("view_roster", help = "Shows the combined roster of all staff")
def view_roster():
    staff = Staff.query.all()
    for member in staff:
        schedule = member.schedules
        print("Roster for: ", member)
        for entry in schedule:
            print(entry)


@app.cli.command("clock_in_out", help = "Allows for staff to clock in/out of their shifts")
def clock_in_out():

    staff = Staff.query.all()
    print(staff)
    staff_id = input("Enter the id of the user: ")
    staff_member = Staff.query.get(staff_id)
    print(staff_member)


    schedule = staff_member.schedules
    for shift in schedule:
       print(shift)
    
    schedule_id = int(input("Enter the id of the relevant schedule: "))
 
    entry = Schedule.query.get(schedule_id)


    clock = input("Do you wish to clock in or out? (in/out): ")
    if clock == "in":
        staff_member.clockIn(entry)
    elif clock == "out":
        staff_member.clockOut(entry)
    else:
        print("Invalid Response!")
    entry.setStatus()
        

@app.cli.command("shift_report", help = "Generates a report of all completed shifts")
def shift_report():

    schedules = Schedule.query.all()
    for entry in schedules:
        if(entry.status == "Completed"):
            print(entry)

    


'''
User Commands
'''

# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
def create_user_command(username, password):
    create_user(username, password)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli) # add the group to the cli

'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)