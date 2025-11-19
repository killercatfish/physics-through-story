#!/usr/bin/env python3
"""Add episode thumbnail images to the database"""

from app import app, db
from models import PhysicsEpisode

def main():
    with app.app_context():
        # Update all episodes
        episodes = [
            (1, '/static/images/episodes/day-01-thumbnail.jpg'),
            (2, '/static/images/episodes/day-02-thumbnail.jpg'),
            (3, '/static/images/episodes/day-03-thumbnail.jpg'),
            (4, '/static/images/episodes/day-04-thumbnail.jpg'),
            (5, '/static/images/episodes/day-05-thumbnail.jpg'),
        ]
        
        for day_num, image_path in episodes:
            episode = PhysicsEpisode.query.filter_by(day_number=day_num).first()
            if episode:
                episode.thumbnail_url = image_path
                print(f"✓ Updated Day {day_num}: {image_path}")
            else:
                print(f"✗ Day {day_num} not found")
        
        # Save all changes
        db.session.commit()
        print("\n✅ All episode images updated successfully!")
        
        # Verify
        print("\n📸 Current images:")
        for ep in PhysicsEpisode.query.all():
            status = "✓" if ep.thumbnail_url else "✗"
            print(f"{status} Day {ep.day_number}: {ep.thumbnail_url or 'No image'}")

if __name__ == '__main__':
    main()