from App.database import db

class Schedule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    shift_id = db.Column(db.Integer, db.ForeignKey('shift.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    clockedIn = db.Column(db.Boolean, default = False)
    clockedOut = db.Column(db.Boolean, default = False)
    status = db.Column(db.String(50), default = "Upcoming")

    staff = db.relationship('Staff', backref=db.backref('schedules', lazy=True))
    shift = db.relationship('Shift', backref=db.backref('schedules', lazy=True))

    def __init__(self, staff_id, shift_id, date,):
        self.staff_id = staff_id
        self.shift_id = shift_id
        self.date = date

    def setStatus(self):
        if self.clockedIn and self.clockedOut:
            self.status = "Completed"
            db.session.commit()
            print("Shift Completed!")
        

    def __repr__(self):
        return f'<Schedule {self.id} - Date: {self.date} - Status: {self.status} (Clocked in: {self.clockedIn}  Clocked out: {self.clockedOut})>'