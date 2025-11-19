#!/usr/bin/env python3
"""Add new models for interactive features"""

from app import app, db
from models import User
from datetime import datetime

# New models to add to models.py
NEW_MODELS = '''

class StudentProgress(db.Model):
    """Track student progress through episodes"""
    __tablename__ = 'student_progress'
    
    id = db.Column(db.Integer, primary_key=True)
    student_email = db.Column(db.String(120), nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey('physics_episodes.id'))
    
    # Progress tracking
    watched = db.Column(db.Boolean, default=False)
    watched_date = db.Column(db.DateTime)
    worksheet_completed = db.Column(db.Boolean, default=False)
    practice_completed = db.Column(db.Boolean, default=False)
    score = db.Column(db.Integer)  # Percentage 0-100
    
    # Timestamps
    started_date = db.Column(db.DateTime, default=datetime.utcnow)
    completed_date = db.Column(db.DateTime)
    
    # Relationships
    episode = db.relationship('PhysicsEpisode', backref='student_progress')


class WorksheetAnswer(db.Model):
    """Store student worksheet answers"""
    __tablename__ = 'worksheet_answers'
    
    id = db.Column(db.Integer, primary_key=True)
    student_email = db.Column(db.String(120), nullable=False)
    episode_id = db.Column(db.Integer, db.ForeignKey('physics_episodes.id'))
    question_id = db.Column(db.String(50))  # e.g., "q1_displacement"
    
    answer = db.Column(db.Text)
    is_correct = db.Column(db.Boolean)
    attempts = db.Column(db.Integer, default=1)
    
    submitted_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    episode = db.relationship('PhysicsEpisode')


class StudentAchievement(db.Model):
    """Gamification: badges and achievements"""
    __tablename__ = 'student_achievements'
    
    id = db.Column(db.Integer, primary_key=True)
    student_email = db.Column(db.String(120), nullable=False)
    
    achievement_type = db.Column(db.String(50))  # 'badge', 'streak', 'milestone'
    achievement_name = db.Column(db.String(100))  # 'Velocity Master', 'Week Streak'
    achievement_icon = db.Column(db.String(50))  # emoji or icon class
    
    earned_date = db.Column(db.DateTime, default=datetime.utcnow)
    xp_earned = db.Column(db.Integer, default=0)


class StudentStats(db.Model):
    """Overall student statistics"""
    __tablename__ = 'student_stats'
    
    id = db.Column(db.Integer, primary_key=True)
    student_email = db.Column(db.String(120), unique=True, nullable=False)
    student_name = db.Column(db.String(100))
    
    # Stats
    total_xp = db.Column(db.Integer, default=0)
    level = db.Column(db.Integer, default=1)
    episodes_completed = db.Column(db.Integer, default=0)
    problems_solved = db.Column(db.Integer, default=0)
    current_streak = db.Column(db.Integer, default=0)
    longest_streak = db.Column(db.Integer, default=0)
    
    # Timestamps
    joined_date = db.Column(db.DateTime, default=datetime.utcnow)
    last_activity = db.Column(db.DateTime, default=datetime.utcnow)
'''

print("📝 NEW MODELS TO ADD:")
print("=" * 60)
print(NEW_MODELS)
print("=" * 60)
print("\n✅ Copy these model definitions to models.py")
print("💡 Then run: python update_database.py")