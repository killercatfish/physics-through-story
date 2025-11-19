# Physics Through Story - Flask Web Application

A dual-purpose educational platform hosting:
1. **Physics Through Story** - Physics curriculum taught through hard science fiction
2. **Hard Sci-Fi Deep Dives** - AI-generated podcasts exploring books as teaching tools

## Quick Start

### 1. Install Dependencies

```bash
cd /home/claude/physics-through-story
pip install -r requirements.txt --break-system-packages
```

### 2. Initialize Database & Seed Data

```bash
# Initialize the database
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database created!')"

# Seed with sample episodes
python seed_data.py
```

### 3. Run the Application

```bash
python app.py
```

The app will be available at: **http://localhost:5000**

### 4. Login to Teacher Dashboard

- URL: http://localhost:5000/teach/login
- Username: `teacher`
- Password: `password123`

⚠️ **IMPORTANT:** Change this password in production!

---

## Project Structure

```
physics-through-story/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── models.py              # Database models
├── forms.py               # WTForms form classes
├── utils.py               # Helper functions
├── seed_data.py           # Database seeding script
├── requirements.txt       # Python dependencies
│
├── static/
│   ├── css/
│   │   └── custom.css     # Custom styling
│   ├── js/
│   │   └── custom.js      # Custom JavaScript
│   ├── images/
│   │   └── episodes/      # Episode thumbnails
│   └── materials/         # Course materials (PDFs)
│       ├── day-01/
│       ├── day-02/
│       └── ...
│
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── about.html         # About page
│   ├── submission_success.html
│   ├── physics/
│   │   ├── episodes.html  # Episodes listing
│   │   ├── episode.html   # Individual episode
│   │   ├── submit.html    # Work submission
│   │   └── units.html
│   ├── scifi/
│   │   └── episodes.html
│   └── teach/
│       ├── login.html
│       └── dashboard.html
│
└── uploads/
    └── submissions/       # Student work uploads
```

---

## Features

### ✅ Implemented (MVP)

**Public Features:**
- Home page with featured episodes
- Physics episodes browser with filters (unit, difficulty)
- Individual episode pages with audio/video embeds
- Downloadable companion materials (PDFs)
- Student work submission form with file upload
- Sci-Fi Deep Dives podcast section
- About page explaining educational philosophy
- Responsive Bootstrap 5 design

**Teacher Features:**
- Login/logout system
- Dashboard to view all submissions
- Filter submissions (graded/ungraded)
- View individual submission details
- Download submitted files
- Grade submissions with feedback

**Technical:**
- SQLite database (dev)
- Flask-WTF forms with validation
- Secure file uploads
- User authentication
- Bootstrap 5 responsive UI
- Custom CSS theming

---

## Usage Guide

### Adding New Episodes

You can add episodes via Python script or database directly:

```python
from app import app, db
from models import PhysicsEpisode
import json

with app.app_context():
    episode = PhysicsEpisode(
        day_number=6,
        title='Forces & Newton\'s First Law',
        topic='Inertia',
        unit='Forces',
        description='Learn about forces and Newton\'s First Law of Motion.',
        duration='16:30',
        audio_url='https://open.spotify.com/episode/YOUR_ID',
        youtube_url='https://youtube.com/watch?v=YOUR_ID',
        scifi_books=json.dumps(['Project Hail Mary']),
        scifi_scenes='When Grace experiences zero gravity...',
        akbs_examples='Objects in your aquaponics system...',
        guided_notes_pdf='/materials/day-06/guided-notes.pdf',
        difficulty='Intro'
    )
    db.session.add(episode)
    db.session.commit()
    print('Episode added!')
```

### Adding Course Materials

1. Create directory: `static/materials/day-XX/`
2. Add PDFs:
   - `guided-notes.pdf`
   - `algebra-review.pdf`
   - `practice-problems.pdf`
   - `answer-key.pdf`
3. Update episode record with file paths

### Managing Submissions

**View all submissions:**
```bash
# Login to dashboard at /teach/dashboard
# Or query database:
python -c "from app import app, db; from models import Submission; \
app.app_context().push(); \
for s in Submission.query.all(): print(f'{s.student_name} - {s.episode.title}')"
```

**Download files programmatically:**
Submissions are stored in: `uploads/submissions/YYYY/MM/filename`

---

## Configuration

### Environment Variables

Create a `.env` file for production:

```bash
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-here
DATABASE_URL=postgresql://user:pass@localhost/dbname

# Email (optional)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Production Deployment

**For Heroku:**
1. Add `Procfile`: `web: gunicorn app:app`
2. Add `runtime.txt`: `python-3.11.0`
3. Add `gunicorn` to requirements.txt
4. Set environment variables in Heroku dashboard

**For PythonAnywhere:**
1. Upload files via Git or web interface
2. Create virtual environment
3. Configure WSGI file to point to app.py
4. Set environment variables in dashboard

---

## Database Models

### PhysicsEpisode
- Episode metadata (day, title, topic, unit)
- Media URLs (audio, YouTube, thumbnail)
- Sci-Fi connections
- AKBS examples
- Material file paths

### SciFiEpisode
- Sci-Fi podcast episodes
- Books/authors discussed
- Topics covered

### Submission
- Student work uploads
- Grading status
- Teacher feedback
- File metadata

### User
- Teacher/admin accounts
- Authentication

---

## Customization

### Change Color Scheme

Edit `static/css/custom.css`:

```css
:root {
    --primary-deep-blue: #1a237e;  /* Change to your brand color */
    --secondary-green: #4caf50;
    --accent-orange: #ff6f00;
}
```

### Add Analytics

Add to `templates/base.html` before `</head>`:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

### Enable Email Notifications

1. Set environment variables (see Configuration)
2. Uncomment email code in `app.py`:
   - Submission confirmations
   - Grading notifications
3. Create email templates in `templates/emails/`

---

## Testing

### Run Locally

```bash
python app.py
# Visit http://localhost:5000
```

### Test Submissions

1. Go to http://localhost:5000/physics/submit
2. Fill out form with test data
3. Upload a PDF/image
4. Check `uploads/submissions/` for file
5. Login to dashboard to view submission

### Test Database

```bash
python
>>> from app import app, db
>>> from models import PhysicsEpisode, Submission
>>> app.app_context().push()
>>> PhysicsEpisode.query.count()
5
>>> Submission.query.count()
0
```

---

## Troubleshooting

### Database Issues

**Reset database:**
```bash
rm physics.db
python -c "from app import app, db; app.app_context().push(); db.create_all()"
python seed_data.py
```

### File Upload Errors

- Check `UPLOAD_FOLDER` exists: `mkdir -p uploads/submissions`
- Verify file size limits in `config.py`
- Check file permissions

### Static Files Not Loading

- Verify Flask is serving static files
- Check file paths in templates
- Clear browser cache

---

## Next Steps

### Phase 2 Features (TODO)

- [ ] Email confirmations (Flask-Mail)
- [ ] Progress tracking for students
- [ ] Export submissions to CSV
- [ ] Search/filter episodes
- [ ] Admin panel for adding episodes via web UI
- [ ] Video tutorials page
- [ ] Discussion forum
- [ ] Auto-graded quizzes

### Content Expansion

- [ ] Add remaining Kinematics episodes (Days 3-5)
- [ ] Create Forces unit (Days 6-10)
- [ ] Add Energy unit (Days 11-15)
- [ ] More Sci-Fi Deep Dive episodes
- [ ] Create episode thumbnails
- [ ] Record/upload audio for all episodes

---

## Support & Contributing

**Questions?** Contact: contact@physicsthroughstory.com

**Bug reports:** Create an issue or submit a pull request

**Educational philosophy:** Based on AKBS/STEM DREAM initiative

---

## License

© 2025 Physics Through Story

Part of AKBS/STEM DREAM Educational Initiative

---

## Credits

**Created by:** Josh  
**Teaching Framework:** AKBS (Aquaponics Knowledge Base System)  
**Inspired by:** Andy Weir, Neal Stephenson, Kim Stanley Robinson  
**AI Tools:** NotebookLM, ChatGPT  
**Built with:** Flask, Bootstrap 5, SQLAlchemy
