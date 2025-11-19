#!/usr/bin/env python3
"""Add Spotify episodes - with verbose output and error handling"""

import sys
from app import app, db
from models import PhysicsEpisode

def main():
    # Spotify episode URLs
    spotify_episodes = {
        1: 'https://open.spotify.com/episode/e3b5mtg',
        2: 'https://open.spotify.com/episode/e3b5nca',
        3: 'https://open.spotify.com/episode/e3b6ecl',
        4: 'https://open.spotify.com/episode/e3b6jou',
        5: 'https://open.spotify.com/episode/e3b6k1k',
    }
    
    try:
        print("=" * 60)
        print("🎵 ADDING SPOTIFY EPISODES")
        print("=" * 60)
        
        with app.app_context():
            # First, check how many episodes exist
            total_episodes = PhysicsEpisode.query.count()
            print(f"\n📊 Total episodes in database: {total_episodes}")
            
            if total_episodes == 0:
                print("\n❌ ERROR: No episodes found in database!")
                print("   Run: python seed_data.py")
                sys.exit(1)
            
            print("\n🔄 Updating episodes...\n")
            
            updated_count = 0
            for day_num, spotify_url in spotify_episodes.items():
                episode = PhysicsEpisode.query.filter_by(day_number=day_num).first()
                
                if episode:
                    old_url = episode.audio_url
                    episode.audio_url = spotify_url
                    
                    print(f"✓ Day {day_num}: {episode.title}")
                    print(f"  Old: {old_url or 'None'}")
                    print(f"  New: {spotify_url}")
                    print()
                    
                    updated_count += 1
                else:
                    print(f"✗ Day {day_num}: Episode not found in database!")
                    print()
            
            # Commit changes
            db.session.commit()
            
            print("=" * 60)
            print(f"✅ SUCCESS! Updated {updated_count} of {len(spotify_episodes)} episodes")
            print("=" * 60)
            
            # Verify
            print("\n🔍 Verification:")
            for ep in PhysicsEpisode.query.order_by(PhysicsEpisode.day_number).all():
                status = "✓" if ep.audio_url else "✗"
                print(f"{status} Day {ep.day_number}: {ep.audio_url or 'No audio'}")
            
            print("\n🎬 Next steps:")
            print("  1. Stop Flask (Ctrl+C)")
            print("  2. Restart: python app.py")
            print("  3. Visit: http://localhost:5001/physics/episode/1")
            print("  4. You should see a Spotify player!")
            
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()