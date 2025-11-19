from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory, abort
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.exceptions import RequestEntityTooLarge
import os
from datetime import datetime

from config import config
from models import db, PhysicsEpisode, SciFiEpisode, Submission, User
from forms import SubmissionForm, LoginForm, GradeForm
from utils import save_submission_file, spotify_embed_code, youtube_embed_code, parse_json_field, format_duration


def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    
    # Flask-Login setup
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Template filters
    app.jinja_env.filters['spotify_embed'] = spotify_embed_code
    app.jinja_env.filters['youtube_embed'] = youtube_embed_code
    app.jinja_env.filters['parse_json'] = parse_json_field
    app.jinja_env.filters['format_duration'] = format_duration
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app


# Create the app
app = create_app(os.getenv('FLASK_ENV', 'development'))


# ============================================================================
# PUBLIC ROUTES
# ============================================================================

@app.route('/')
def index():
    """Home page"""
    # Get featured/latest episode
    latest_physics = PhysicsEpisode.query.filter_by(is_published=True)\
        .order_by(PhysicsEpisode.published_date.desc()).first()
    
    latest_scifi = SciFiEpisode.query.filter_by(is_published=True)\
        .order_by(SciFiEpisode.published_date.desc()).first()
    
    # Get total counts for stats
    total_physics = PhysicsEpisode.query.filter_by(is_published=True).count()
    total_scifi = SciFiEpisode.query.filter_by(is_published=True).count()
    total_submissions = Submission.query.count()
    
    return render_template('index.html',
                         latest_physics=latest_physics,
                         latest_scifi=latest_scifi,
                         total_physics=total_physics,
                         total_scifi=total_scifi,
                         total_submissions=total_submissions)


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')


# ============================================================================
# PHYSICS THROUGH STORY ROUTES
# ============================================================================

@app.route('/physics')
def physics_home():
    """Physics Through Story hub page"""
    return redirect(url_for('physics_episodes'))


@app.route('/physics/episodes')
def physics_episodes():
    """List all physics episodes with filters"""
    page = request.args.get('page', 1, type=int)
    unit = request.args.get('unit', 'all')
    difficulty = request.args.get('difficulty', 'all')
    
    # Base query
    query = PhysicsEpisode.query.filter_by(is_published=True)
    
    # Apply filters
    if unit != 'all':
        query = query.filter_by(unit=unit)
    if difficulty != 'all':
        query = query.filter_by(difficulty=difficulty)
    
    # Pagination
    episodes = query.order_by(PhysicsEpisode.day_number).paginate(
        page=page,
        per_page=app.config['EPISODES_PER_PAGE'],
        error_out=False
    )
    
    # Get unique units and difficulties for filter dropdowns
    units = db.session.query(PhysicsEpisode.unit)\
        .filter_by(is_published=True).distinct().all()
    units = [u[0] for u in units]
    
    difficulties = db.session.query(PhysicsEpisode.difficulty)\
        .filter_by(is_published=True).distinct().all()
    difficulties = [d[0] for d in difficulties if d[0]]
    
    return render_template('physics/episodes.html',
                         episodes=episodes,
                         units=units,
                         difficulties=difficulties,
                         current_unit=unit,
                         current_difficulty=difficulty)


@app.route('/physics/episode/<int:day_number>')
def physics_episode(day_number):
    """Individual episode page"""
    episode = PhysicsEpisode.query.filter_by(
        day_number=day_number,
        is_published=True
    ).first_or_404()
    
    # Get previous and next episodes
    prev_episode = PhysicsEpisode.query.filter(
        PhysicsEpisode.day_number < day_number,
        PhysicsEpisode.is_published == True
    ).order_by(PhysicsEpisode.day_number.desc()).first()
    
    next_episode = PhysicsEpisode.query.filter(
        PhysicsEpisode.day_number > day_number,
        PhysicsEpisode.is_published == True
    ).order_by(PhysicsEpisode.day_number).first()
    
    # Parse JSON fields
    scifi_books = parse_json_field(episode.scifi_books)
    
    return render_template('physics/episode.html',
                         episode=episode,
                         prev_episode=prev_episode,
                         next_episode=next_episode,
                         scifi_books=scifi_books)


@app.route('/physics/units')
def physics_units():
    """View episodes organized by unit"""
    units = {}
    
    # Get all episodes grouped by unit
    episodes = PhysicsEpisode.query.filter_by(is_published=True)\
        .order_by(PhysicsEpisode.day_number).all()
    
    for episode in episodes:
        if episode.unit not in units:
            units[episode.unit] = []
        units[episode.unit].append(episode)
    
    return render_template('physics/units.html', units=units)


@app.route('/physics/resources')
def physics_resources():
    """Resources page with all materials"""
    episodes = PhysicsEpisode.query.filter_by(is_published=True)\
        .order_by(PhysicsEpisode.day_number).all()
    
    # Group by unit
    units = {}
    for episode in episodes:
        if episode.unit not in units:
            units[episode.unit] = []
        units[episode.unit].append(episode)
    
    return render_template('physics/resources.html', units=units)


@app.route('/physics/submit', methods=['GET', 'POST'])
def submit_work():
    """Student work submission form"""
    form = SubmissionForm()
    
    # Populate episode choices
    episodes = PhysicsEpisode.query.filter_by(is_published=True)\
        .order_by(PhysicsEpisode.day_number).all()
    form.episode_id.choices = [(e.id, f'Day {e.day_number}: {e.title}') for e in episodes]
    
    # Pre-fill episode if coming from episode page
    episode_id = request.args.get('episode_id', type=int)
    if episode_id and request.method == 'GET':
        form.episode_id.data = episode_id
    
    if form.validate_on_submit():
        try:
            # Get episode
            episode = PhysicsEpisode.query.get_or_404(form.episode_id.data)
            
            # Save file
            file = form.file.data
            stored_filename, file_path, file_size, file_type = save_submission_file(
                file,
                form.student_name.data,
                episode.day_number
            )
            
            # Create submission record
            submission = Submission(
                student_name=form.student_name.data,
                email=form.email.data,
                episode_id=episode.id,
                assignment_type=form.assignment_type.data,
                original_filename=file.filename,
                stored_filename=stored_filename,
                file_path=file_path,
                file_size=file_size,
                file_type=file_type,
                comments=form.comments.data,
                ip_address=request.remote_addr
            )
            
            db.session.add(submission)
            db.session.commit()
            
            flash(f'✓ Work submitted successfully! Your submission ID is: {submission.submission_uuid}', 'success')
            flash(f'Confirmation email will be sent to: {submission.email}', 'info')
            
            # TODO: Send confirmation email (implement later)
            
            return redirect(url_for('submission_success', uuid=submission.submission_uuid))
            
        except RequestEntityTooLarge:
            flash('File too large! Maximum size is 10MB.', 'error')
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error submitting work: {str(e)}', 'error')
    
    return render_template('physics/submit.html', form=form)


@app.route('/submission/<uuid>')
def submission_success(uuid):
    """Submission confirmation page"""
    submission = Submission.query.filter_by(submission_uuid=uuid).first_or_404()
    return render_template('submission_success.html', submission=submission)


# ============================================================================
# SCI-FI DEEP DIVES ROUTES
# ============================================================================

@app.route('/scifi')
def scifi_home():
    """Sci-Fi Deep Dives hub"""
    return redirect(url_for('scifi_episodes'))


@app.route('/scifi/episodes')
def scifi_episodes():
    """List all sci-fi episodes"""
    page = request.args.get('page', 1, type=int)
    episode_type = request.args.get('type', 'all')
    
    # Base query
    query = SciFiEpisode.query.filter_by(is_published=True)
    
    # Apply filter
    if episode_type != 'all':
        query = query.filter_by(episode_type=episode_type)
    
    # Pagination
    episodes = query.order_by(SciFiEpisode.published_date.desc()).paginate(
        page=page,
        per_page=app.config['EPISODES_PER_PAGE'],
        error_out=False
    )
    
    # Get episode types for filter
    types = db.session.query(SciFiEpisode.episode_type)\
        .filter_by(is_published=True).distinct().all()
    types = [t[0] for t in types if t[0]]
    
    return render_template('scifi/episodes.html',
                         episodes=episodes,
                         types=types,
                         current_type=episode_type)


@app.route('/scifi/episode/<int:episode_id>')
def scifi_episode(episode_id):
    """Individual sci-fi episode page"""
    episode = SciFiEpisode.query.filter_by(
        id=episode_id,
        is_published=True
    ).first_or_404()
    
    # Parse JSON fields
    books = parse_json_field(episode.books)
    authors = parse_json_field(episode.authors)
    topics = parse_json_field(episode.topics)
    
    return render_template('scifi/episode.html',
                         episode=episode,
                         books=books,
                         authors=authors,
                         topics=topics)


# ============================================================================
# TEACHER DASHBOARD ROUTES
# ============================================================================

@app.route('/teach/login', methods=['GET', 'POST'])
def login():
    """Teacher/admin login"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            # Redirect to next page or dashboard
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('teach/login.html', form=form)


@app.route('/teach/logout')
@login_required
def logout():
    """Logout"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/teach/dashboard')
@login_required
def dashboard():
    """Teacher dashboard"""
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', 'all')
    
    # Base query
    query = Submission.query
    
    # Apply status filter
    if status_filter == 'ungraded':
        query = query.filter_by(graded=False)
    elif status_filter == 'graded':
        query = query.filter_by(graded=True)
    
    # Pagination
    submissions = query.order_by(Submission.submitted_date.desc()).paginate(
        page=page,
        per_page=app.config['SUBMISSIONS_PER_PAGE'],
        error_out=False
    )
    
    # Stats
    total_submissions = Submission.query.count()
    ungraded_count = Submission.query.filter_by(graded=False).count()
    graded_count = Submission.query.filter_by(graded=True).count()
    
    return render_template('teach/dashboard.html',
                         submissions=submissions,
                         status_filter=status_filter,
                         total_submissions=total_submissions,
                         ungraded_count=ungraded_count,
                         graded_count=graded_count)


@app.route('/teach/submission/<int:submission_id>', methods=['GET', 'POST'])
@login_required
def view_submission(submission_id):
    """View and grade a submission"""
    submission = Submission.query.get_or_404(submission_id)
    form = GradeForm()
    
    # Pre-fill form if already graded
    if request.method == 'GET' and submission.graded:
        form.grade.data = submission.grade
        form.feedback.data = submission.teacher_feedback
    
    if form.validate_on_submit():
        submission.graded = True
        submission.grade = form.grade.data
        submission.teacher_feedback = form.feedback.data
        submission.graded_date = datetime.utcnow()
        submission.graded_by = current_user.full_name or current_user.username
        
        db.session.commit()
        
        flash(f'Grade saved for {submission.student_name}', 'success')
        
        # TODO: Send email notification to student
        
        return redirect(url_for('dashboard'))
    
    return render_template('teach/submission.html',
                         submission=submission,
                         form=form)


@app.route('/teach/download/<int:submission_id>')
@login_required
def download_submission(submission_id):
    """Download a student's submitted file"""
    submission = Submission.query.get_or_404(submission_id)
    
    # Get directory and filename
    directory = os.path.dirname(submission.file_path)
    filename = os.path.basename(submission.file_path)
    
    return send_from_directory(directory, filename,
                             as_attachment=True,
                             download_name=submission.original_filename)


# ============================================================================
# MATERIAL DOWNLOAD ROUTES
# ============================================================================

@app.route('/download/material/<path:filename>')
def download_material(filename):
    """Download course materials (PDFs)"""
    # Materials are in static/materials/
    materials_dir = os.path.join(app.root_path, 'static', 'materials')
    
    if not os.path.exists(os.path.join(materials_dir, filename)):
        abort(404)
    
    return send_from_directory(materials_dir, filename, as_attachment=True)


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return render_template('errors/404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    db.session.rollback()
    return render_template('errors/500.html'), 500


@app.errorhandler(RequestEntityTooLarge)
def file_too_large(error):
    """File too large error"""
    flash('File too large! Maximum size is 10MB.', 'error')
    return redirect(url_for('submit_work'))

# ============================================================================
# WORKSHEETS
# ============================================================================

@app.route('/physics/episode/<int:day_number>/worksheet')
def interactive_worksheet(day_number):
    """Interactive worksheet for episode"""
    episode = PhysicsEpisode.query.filter_by(
        day_number=day_number,
        is_published=True
    ).first_or_404()
    
    return render_template('physics/interactive_worksheet.html', episode=episode)


@app.route('/physics/calculators')
def physics_calculators():
    """Live physics calculators"""
    return render_template('physics/calculator.html')


# ============================================================================
# CLI COMMANDS
# ============================================================================

@app.cli.command()
def init_db():
    """Initialize the database"""
    db.create_all()
    print('Database initialized!')


@app.cli.command()
def seed_data():
    """Seed database with sample data"""
    from seed_data import seed_sample_episodes
    seed_sample_episodes()
    print('Sample data seeded!')


# ============================================================================
# RUN
# ============================================================================

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
