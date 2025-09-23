from App.database import db
from .user import User
from .schedule import Schedule

class Admin(User):
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    def __init__(self, username, password):
       super().__init__(username, password)

    def schedule_shift(self, staff, shift, date):
        new_schedule = Schedule(staff_id=staff.id, shift_id=shift.id, date=date)
        staff.schedules.append(new_schedule)
        db.session.add(new_schedule)
        db.session.commit()
        return new_schedule
    
    def __repr__(self):
        return f'<Admin {self.id}: {self.username}>'