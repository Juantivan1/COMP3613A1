from App.database import db
from.user import User

class Staff(User):
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    def __init__(self, username, password):
       super().__init__(username, password)

    def clockIn(self, schedule):
        schedule.clockedIn = True
        db.session.commit()
        print("Clocked in successfully!")

    def clockOut(self, schedule):
        schedule.clockedOut = True
        db.session.commit()
        print("Clocked out successfully!")

    def __repr__(self):
        return f'<Staff {self.id}: {self.username}>'