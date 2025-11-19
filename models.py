from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import uuid

db = SQLAlchemy()


class PhysicsEpisode(db.Model):
    """Physics Through Story episodes"""
    __tablename__ = 'physics_episodes'
    
    id = db.Column(db.Integer, primary_key=True)
    day_number = db.Column(db.Integer, unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    topic = db.Column(db.String(100), nullable=False)
    unit = db.Column(db.String(50), nullable=False)  # Kinematics, Forces, Energy, etc.
    description = db.Column(db.Text)
    duration = db.Column(db.String(20))  # "15:23"
    
    # Media URLs
    audio_url = db.Column(db.String(300))  # Spotify embed or MP3 URL
    youtube_url = db.Column(db.String(300))
    thumbnail_url = db.Column(db.String(300))
    
    # Sci-Fi Connections (JSON stored as text)
    scifi_books = db.Column(db.Text)  # JSON string: ["Project Hail Mary", "The Martian"]
    scifi_scenes = db.Column(db.Text)
    
    # AKBS Connections
    akbs_examples = db.Column(db.Text)
    
    # Materials (file paths relative to static/)
    guided_notes_pdf = db.Column(db.String(300))
    algebra_review_pdf = db.Column(db.String(300))
    practice_problems_pdf = db.Column(db.String(300))
    answer_key_pdf = db.Column(db.String(300))
    
    # Metadata
    published_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_published = db.Column(db.Boolean, default=True)
    difficulty = db.Column(db.String(20))  # Intro, Intermediate, Advanced
    
    # Relationships
    submissions = db.relationship('Submission', backref='episode', lazy='dynamic')
    
    def __repr__(self):
        return f'<PhysicsEpisode Day {self.day_number}: {self.title}>'
    
    @property
    def badge_class(self):
        """Return Bootstrap badge class based on unit"""
        badges = {
            'Kinematics': 'badge-kinematics',
            'Forces': 'badge-forces',
            'Energy': 'badge-energy',
            'Momentum': 'badge-momentum'
        }
        return badges.get(self.unit, 'bg-secondary')


class SciFiEpisode(db.Model):
    """Hard Sci-Fi Deep Dive episodes"""
    __tablename__ = 'scifi_episodes'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    episode_type = db.Column(db.String(50))  # Educational, Exploratory, Deep Dive
    description = db.Column(db.Text)
    
    # Books discussed (JSON stored as text)
    books = db.Column(db.Text)  # JSON string
    authors = db.Column(db.Text)  # JSON string
    
    # Media
    audio_url = db.Column(db.String(300))
    youtube_url = db.Column(db.String(300))
    spotify_url = db.Column(db.String(300))
    thumbnail_url = db.Column(db.String(300))
    duration = db.Column(db.String(20))
    
    # Content tags (JSON stored as text)
    topics = db.Column(db.Text)  # JSON string
    
    # Metadata
    published_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_published = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<SciFiEpisode: {self.title}>'


class Submission(db.Model):
    """Student work submissions"""
    __tablename__ = 'submissions'
    
    id = db.Column(db.Integer, primary_key=True)
    submission_uuid = db.Column(db.String(36), unique=True, default=lambda: str(uuid.uuid4()))
    
    # Student info
    student_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    
    # Assignment info
    episode_id = db.Column(db.Integer, db.ForeignKey('physics_episodes.id'))
    assignment_type = db.Column(db.String(50))  # Guided Notes, Practice Problems, etc.
    
    # File info
    original_filename = db.Column(db.String(200))
    stored_filename = db.Column(db.String(200))
    file_path = db.Column(db.String(300))
    file_size = db.Column(db.Integer)  # bytes
    file_type = db.Column(db.String(20))
    
    # Student notes/questions
    comments = db.Column(db.Text)
    
    # Grading
    graded = db.Column(db.Boolean, default=False)
    grade = db.Column(db.String(10))
    teacher_feedback = db.Column(db.Text)
    graded_date = db.Column(db.DateTime)
    graded_by = db.Column(db.String(100))
    
    # Metadata
    submitted_date = db.Column(db.DateTime, default=datetime.utcnow)
    ip_address = db.Column(db.String(45))
    
    # Email confirmation
    confirmation_sent = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f'<Submission {self.submission_uuid}: {self.student_name}>'
    
    @property
    def file_size_mb(self):
        """Return file size in MB"""
        if self.file_size:
            return round(self.file_size / (1024 * 1024), 2)
        return 0


class User(UserMixin, db.Model):
    """Teachers/Admins"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200))
    role = db.Column(db.String(20), default='teacher')  # teacher, admin
    
    # Profile
    full_name = db.Column(db.String(100))
    created_date = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'
