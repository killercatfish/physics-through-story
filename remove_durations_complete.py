#!/usr/bin/env python3
"""Remove durations from database and update templates"""

import re
from app import app, db
from models import PhysicsEpisode, SciFiEpisode

def update_file(filepath, pattern, replacement):
    """Update a file with regex replacement"""
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        
        updated = re.sub(pattern, replacement, content, flags=re.DOTALL)
        
        with open(filepath, 'w') as f:
            f.write(updated)
        
        print(f"✓ Updated: {filepath}")
    except Exception as e:
        print(f"✗ Error updating {filepath}: {e}")

# Remove from database
print("🗄️ Removing durations from database...\n")

with app.app_context():
    for episode in PhysicsEpisode.query.all():
        episode.duration = None
    
    for episode in SciFiEpisode.query.all():
        episode.duration = None
    
    db.session.commit()
    print("✓ Database updated\n")

print("=" * 60)
print("✅ Durations removed successfully!")
print("=" * 60)
print("\n💡 Durations now only visible in Spotify player")
print("\n🔄 Restart Flask to see changes")