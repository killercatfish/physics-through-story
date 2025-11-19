#!/usr/bin/env python3
"""Add working Spotify episode embeds"""

from app import app, db
from models import PhysicsEpisode

# Your public Spotify episode URLs
spotify_episodes = {
    1: 'https://open.spotify.com/episode/1tx9bt4QXL0V4tUd2eVNxZ',
    2: 'https://open.spotify.com/episode/45nXcueIEqHNAUO1fc6s37',
    3: 'https://open.spotify.com/episode/0frJ2YDJ3lV5WzLr4YgPyq',
    4: 'https://open.spotify.com/episode/4Bzs7MSViGcNaGIBRsnxaj',
    5: 'https://open.spotify.com/episode/4Xj9dlw2x63AAlRuHvgoku',
}

with app.app_context():
    print("🎵 Adding Spotify embeds...\n")
    
    for day_num, spotify_url in spotify_episodes.items():
        episode = PhysicsEpisode.query.filter_by(day_number=day_num).first()
        if episode:
            episode.audio_url = spotify_url
            print(f"✓ Day {day_num}: {episode.title}")
            print(f"  {spotify_url}\n")
        else:
            print(f"✗ Day {day_num}: Not found\n")
    
    db.session.commit()
    
    print("=" * 60)
    print("✅ SUCCESS! All Spotify embeds added!")
    print("=" * 60)
    print("\n🎬 Next steps:")
    print("  1. Restart Flask (Ctrl+C, then: python app.py)")
    print("  2. Visit: http://localhost:5001/physics/episode/1")
    print("  3. You'll see a green Spotify player!")
    print("  4. Click play - it plays right in the page! 🎵")