from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import StringField, TextAreaField, SelectField, SubmitField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Optional


class SubmissionForm(FlaskForm):
    """Form for students to submit their work"""
    student_name = StringField('Your Name', validators=[
        DataRequired(message='Please enter your name'),
        Length(min=2, max=100)
    ])
    
    email = StringField('Email Address', validators=[
        DataRequired(message='Please enter your email'),
        Email(message='Please enter a valid email address')
    ])
    
    episode_id = SelectField('Episode', coerce=int, validators=[
        DataRequired(message='Please select an episode')
    ])
    
    assignment_type = SelectField('Assignment Type', choices=[
        ('Guided Notes', 'Guided Notes'),
        ('Practice Problems', 'Practice Problems'),
        ('Both', 'Both'),
        ('Other', 'Other')
    ], validators=[DataRequired()])
    
    file = FileField('Upload Your Work', validators=[
        FileRequired(message='Please select a file to upload'),
        FileAllowed(['pdf', 'docx', 'doc', 'jpg', 'jpeg', 'png'], 
                   'Only PDF, DOCX, and image files are allowed')
    ])
    
    comments = TextAreaField('Questions or Comments (optional)', validators=[
        Optional(),
        Length(max=1000)
    ])
    
    submit = SubmitField('Submit Work')


class LoginForm(FlaskForm):
    """Teacher/Admin login form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=80)
    ])
    
    password = PasswordField('Password', validators=[
        DataRequired()
    ])
    
    remember_me = BooleanField('Remember Me')
    
    submit = SubmitField('Login')


class GradeForm(FlaskForm):
    """Form for grading submissions"""
    grade = SelectField('Grade', choices=[
        ('', 'Select Grade'),
        ('A', 'A - Excellent'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B', 'B - Good'),
        ('B-', 'B-'),
        ('C+', 'C+'),
        ('C', 'C - Satisfactory'),
        ('C-', 'C-'),
        ('D', 'D - Needs Improvement'),
        ('F', 'F - Incomplete'),
        ('Complete', 'Complete/Pass'),
        ('Incomplete', 'Incomplete/Needs Revision')
    ], validators=[DataRequired()])
    
    feedback = TextAreaField('Feedback for Student', validators=[
        Optional(),
        Length(max=2000)
    ])
    
    submit = SubmitField('Save Grade & Send Feedback')
