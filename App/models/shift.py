from App.database import db
from datetime import *

class Shift(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    startTime = db.Column(db.Time, nullable=False)
    endTime = db.Column(db.Time, nullable=False)

    def __init__(self, startTime, endTime):
        self.startTime = startTime
        self.endTime = endTime

    def __repr__(self):
        return f'<Shift {self.id}: {self.startTime.strftime("%I:%M %p")} to {self.endTime.strftime("%I:%M %p")}>'