"""
Seed database with sample physics and sci-fi episodes
Run with: flask seed-data
"""

from app import app, db
from models import PhysicsEpisode, SciFiEpisode, User
import json


def seed_sample_episodes():
    """Add sample episodes to database"""
    
    with app.app_context():
        # Clear existing data (optional - comment out if you want to preserve)
        # db.drop_all()
        # db.create_all()
        
        # ===================================================================
        # PHYSICS EPISODES
        # ===================================================================
        
        physics_episodes = [
            {
                'day_number': 1,
                'title': 'Position, Velocity & Displacement',
                'topic': 'Kinematics Fundamentals',
                'unit': 'Kinematics',
                'description': '''Learn the foundations of motion - how position changes over time. 
                Master the concepts of displacement and velocity through Ryland Grace's navigation challenges 
                in Project Hail Mary.''',
                'duration': '15:23',
                'audio_url': '',  # Add your Spotify URL
                'youtube_url': '',  # Add your YouTube URL
                'thumbnail_url': '/static/images/episodes/day-01-thumbnail.jpg',
                'scifi_books': json.dumps(['Project Hail Mary', 'The Martian']),
                'scifi_scenes': '''Every time Ryland Grace needs to track his position relative to Tau Ceti, 
                calculate Rocky's approach speed, or measure Astrophage breeding rates, he's using the exact 
                physics you'll learn in this episode.''',
                'akbs_examples': '''Your aquaponics system demonstrates kinematics: water level at 9am vs 10am 
                is displacement. The rate of level change is velocity. Track pH changes over time to see 
                rate of change in action.''',
                'guided_notes_pdf': '/materials/day-01/guided-notes.pdf',
                'algebra_review_pdf': '/materials/day-01/algebra-review.pdf',
                'practice_problems_pdf': '/materials/day-01/practice-problems.pdf',
                'answer_key_pdf': '/materials/day-01/answer-key.pdf',
                'difficulty': 'Intro'
            },
            {
                'day_number': 2,
                'title': 'Acceleration - When Velocity Changes',
                'topic': 'Acceleration',
                'unit': 'Kinematics',
                'description': '''Understand acceleration - the rate of change of velocity. Learn through 
                spacecraft engine burns and everyday examples.''',
                'duration': '16:45',
                'audio_url': '',
                'youtube_url': '',
                'thumbnail_url': '/static/images/episodes/day-02-thumbnail.jpg',
                'scifi_books': json.dumps(['Project Hail Mary']),
                'scifi_scenes': '''When Grace fires the engines to decelerate toward Tau Ceti, he's 
                experiencing acceleration. Every thrust adjustment is a calculated acceleration problem.''',
                'akbs_examples': '''Pump startup in your aquaponics system creates acceleration - water flow 
                rate changes over time. Track how quickly pH changes when you add nutrients.''',
                'guided_notes_pdf': '/materials/day-02/guided-notes.pdf',
                'algebra_review_pdf': '/materials/day-02/algebra-review.pdf',
                'practice_problems_pdf': '/materials/day-02/practice-problems.pdf',
                'answer_key_pdf': '/materials/day-02/answer-key.pdf',
                'difficulty': 'Intro'
            },
            {
                'day_number': 3,
                'title': 'Kinematic Equations',
                'topic': 'Equations of Motion',
                'unit': 'Kinematics',
                'description': '''Master the four kinematic equations that let you solve any motion problem 
                with constant acceleration.''',
                'duration': '18:12',
                'audio_url': '',
                'youtube_url': '',
                'thumbnail_url': '/static/images/episodes/day-03-thumbnail.jpg',
                'scifi_books': json.dumps(['Project Hail Mary', 'The Martian']),
                'scifi_scenes': '''These equations are how Grace calculates arrival times, how Watney plans 
                rover trips, and how real mission controllers plan spacecraft trajectories.''',
                'akbs_examples': '''Use these equations to predict when your tank will reach target water 
                level, or how long until pH stabilizes.''',
                'guided_notes_pdf': '/materials/day-03/guided-notes.pdf',
                'algebra_review_pdf': '/materials/day-03/algebra-review.pdf',
                'practice_problems_pdf': '/materials/day-03/practice-problems.pdf',
                'answer_key_pdf': '/materials/day-03/answer-key.pdf',
                'difficulty': 'Intermediate'
            },
            {
                'day_number': 4,
                'title': 'Free Fall & Gravity',
                'topic': 'Gravitational Acceleration',
                'unit': 'Kinematics',
                'description': '''Explore free fall and gravitational acceleration. Why do all objects fall 
                at the same rate? What happens in low gravity?''',
                'duration': '17:30',
                'audio_url': '',
                'youtube_url': '',
                'thumbnail_url': '/static/images/episodes/day-04-thumbnail.jpg',
                'scifi_books': json.dumps(['Project Hail Mary', 'The Martian']),
                'scifi_scenes': '''Grace experiences different gravity levels on different celestial bodies. 
                Watney's movements on Mars (0.38g) are governed by these principles.''',
                'akbs_examples': '''Objects falling in water demonstrate drag forces competing with gravity. 
                Your fish experience buoyancy forces balancing weight.''',
                'guided_notes_pdf': '/materials/day-04/guided-notes.pdf',
                'algebra_review_pdf': '/materials/day-04/algebra-review.pdf',
                'practice_problems_pdf': '/materials/day-04/practice-problems.pdf',
                'answer_key_pdf': '/materials/day-04/answer-key.pdf',
                'difficulty': 'Intermediate'
            },
            {
                'day_number': 5,
                'title': 'Projectile Motion',
                'topic': '2D Motion',
                'unit': 'Kinematics',
                'description': '''Combine horizontal and vertical motion to understand projectiles. Learn to 
                break 2D motion into components.''',
                'duration': '19:05',
                'audio_url': '',
                'youtube_url': '',
                'thumbnail_url': '/static/images/episodes/day-05-thumbnail.jpg',
                'scifi_books': json.dumps(['The Martian']),
                'scifi_scenes': '''Watney's potato trajectory calculations, orbital insertion burns, and 
                any thrown object in reduced gravity demonstrate projectile motion.''',
                'akbs_examples': '''Water arcing from a pump follows parabolic projectile motion. The spray 
                pattern demonstrates decomposition into horizontal and vertical components.''',
                'guided_notes_pdf': '/materials/day-05/guided-notes.pdf',
                'algebra_review_pdf': '/materials/day-05/algebra-review.pdf',
                'practice_problems_pdf': '/materials/day-05/practice-problems.pdf',
                'answer_key_pdf': '/materials/day-05/answer-key.pdf',
                'difficulty': 'Intermediate'
            }
        ]
        
        # Add physics episodes
        for ep_data in physics_episodes:
            # Check if episode already exists
            existing = PhysicsEpisode.query.filter_by(day_number=ep_data['day_number']).first()
            if not existing:
                episode = PhysicsEpisode(**ep_data)
                db.session.add(episode)
                print(f"Added Physics Episode Day {ep_data['day_number']}: {ep_data['title']}")
        
        # ===================================================================
        # SCI-FI EPISODES
        # ===================================================================
        
        scifi_episodes = [
            {
                'title': 'What Connects These 5 Hard Sci-Fi Masterpieces?',
                'episode_type': 'Exploratory',
                'description': '''An AI-generated discussion exploring the patterns, themes, and ideas that 
                connect Project Hail Mary, Cryptonomicon, Baroque Cycle, Termination Shock, and Ministry 
                for the Future. What kind of reader gravitates to all five? How do these authors teach while 
                they entertain?''',
                'books': json.dumps(['Project Hail Mary', 'Cryptonomicon', 'Baroque Cycle', 
                                    'Termination Shock', 'Ministry for the Future']),
                'authors': json.dumps(['Andy Weir', 'Neal Stephenson', 'Kim Stanley Robinson']),
                'audio_url': '',
                'youtube_url': '',
                'spotify_url': '',
                'thumbnail_url': '/static/images/scifi/episode-01-thumbnail.jpg',
                'duration': '42:15',
                'topics': json.dumps(['Systems Thinking', 'Hard Sci-Fi', 'Problem Solving', 'Education'])
            },
            {
                'title': 'Learning Through Story: Hard Sci-Fi as Educational Philosophy',
                'episode_type': 'Educational',
                'description': '''These five books teach complex systems through narrative immersion rather 
                than traditional instruction. Readers absorb deep technical knowledge because they're 
                emotionally invested in characters solving real problems. This mirrors the AKBS approach 
                to education.''',
                'books': json.dumps(['Project Hail Mary', 'Cryptonomicon', 'Baroque Cycle', 
                                    'Termination Shock', 'Ministry for the Future']),
                'authors': json.dumps(['Andy Weir', 'Neal Stephenson', 'Kim Stanley Robinson']),
                'audio_url': '',
                'youtube_url': '',
                'spotify_url': '',
                'thumbnail_url': '/static/images/scifi/episode-02-thumbnail.jpg',
                'duration': '38:50',
                'topics': json.dumps(['Education', 'Pedagogy', 'AKBS', 'Narrative Learning'])
            },
            {
                'title': 'Project Hail Mary: The Science of Last-Ditch Problem Solving',
                'episode_type': 'Deep Dive',
                'description': '''A deep exploration of what makes Project Hail Mary work as both 
                entertainment and education. How Andy Weir teaches orbital mechanics, astrobiology, 
                and scientific method through Ryland Grace's survival journey.''',
                'books': json.dumps(['Project Hail Mary']),
                'authors': json.dumps(['Andy Weir']),
                'audio_url': '',
                'youtube_url': '',
                'spotify_url': '',
                'thumbnail_url': '/static/images/scifi/episode-03-thumbnail.jpg',
                'duration': '35:20',
                'topics': json.dumps(['Astrobiology', 'Orbital Mechanics', 'Problem Solving', 'Physics'])
            }
        ]
        
        # Add sci-fi episodes
        for ep_data in scifi_episodes:
            existing = SciFiEpisode.query.filter_by(title=ep_data['title']).first()
            if not existing:
                episode = SciFiEpisode(**ep_data)
                db.session.add(episode)
                print(f"Added Sci-Fi Episode: {ep_data['title']}")
        
        # ===================================================================
        # CREATE DEFAULT TEACHER ACCOUNT
        # ===================================================================
        
        # Check if teacher account exists
        teacher = User.query.filter_by(username='teacher').first()
        if not teacher:
            teacher = User(
                username='teacher',
                email='teacher@example.com',
                full_name='Demo Teacher',
                role='teacher'
            )
            teacher.set_password('password123')  # CHANGE THIS IN PRODUCTION!
            db.session.add(teacher)
            print("Created default teacher account (username: teacher, password: password123)")
        
        # Commit all changes
        db.session.commit()
        print("\n✓ Database seeded successfully!")
        print(f"  - {len(physics_episodes)} Physics episodes")
        print(f"  - {len(scifi_episodes)} Sci-Fi episodes")
        print("  - 1 Teacher account")
        print("\nNext steps:")
        print("  1. Run: flask run")
        print("  2. Visit: http://localhost:5000")
        print("  3. Login to dashboard: /teach/login (teacher/password123)")


if __name__ == '__main__':
    seed_sample_episodes()
