# Dependencies
* Python3/pip3
* Packages listed in requirements.txt

# Installing Dependencies
```bash
$ pip install -r requirements.txt
```

# CLI Commands
* flask init - (Initializes the database with staff, admins and shifts)
* flask schedule_shift - (Lets an admin schedule shifts to staff in the database)
* flask view_roster - (Shows the combined roster of all staff)
* flask clock_in_out - (Allows for staff to clock in/out of their shifts)
* flask shift_report - (Generates a report of all completed shifts)