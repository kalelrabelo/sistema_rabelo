from datetime import datetime
from src.app import db

class CommandLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    admin_username = db.Column(db.String(80), nullable=True)
    command = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), nullable=False, default='success')  # success, error, pending
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    ip_address = db.Column(db.String(45), nullable=True)
    
    # Relacionamento com User
    admin = db.relationship('User', backref=db.backref('command_logs', lazy=True))

    def __repr__(self):
        return f'<CommandLog {self.admin_username}: {self.command[:50]}...>'

    def to_dict(self):
        return {
            'id': self.id,
            'admin_id': self.admin_id,
            'admin_username': self.admin_username,
            'command': self.command,
            'response': self.response,
            'status': self.status,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'ip_address': self.ip_address
        }

