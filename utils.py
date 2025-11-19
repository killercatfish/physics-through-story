import os
from werkzeug.utils import secure_filename
from datetime import datetime
import uuid
from flask import current_app
import json


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


def save_submission_file(file, student_name, episode_number):
    """
    Save uploaded file with secure naming
    Returns: (stored_filename, file_path, file_size, file_type)
    """
    if not allowed_file(file.filename):
        raise ValueError('File type not allowed')
    
    # Generate secure filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    unique_id = str(uuid.uuid4())[:8]
    extension = file.filename.rsplit('.', 1)[1].lower()
    
    # Format: 20251118_143022_abc123ef_JohnDoe_Day01.pdf
    safe_name = secure_filename(student_name.replace(' ', ''))[:20]  # Limit length
    stored_filename = f"{timestamp}_{unique_id}_{safe_name}_Day{episode_number:02d}.{extension}"
    
    # Create directory structure: uploads/submissions/2025/11/
    year_month = datetime.now().strftime('%Y/%m')
    upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], year_month)
    os.makedirs(upload_dir, exist_ok=True)
    
    # Full file path
    file_path = os.path.join(upload_dir, stored_filename)
    
    # Save file
    file.save(file_path)
    
    # Get file size and type
    file_size = os.path.getsize(file_path)
    file_type = extension
    
    return stored_filename, file_path, file_size, file_type


def spotify_embed_code(episode_url):
    """
    Convert Spotify episode URL to embed HTML
    Example: https://open.spotify.com/episode/ABC123
    """
    if not episode_url:
        return None
    
    # Extract episode ID from URL
    try:
        episode_id = episode_url.split('/')[-1].split('?')[0]
    except:
        return None
    
    embed_html = f'''
    <iframe 
        style="border-radius:12px" 
        src="https://open.spotify.com/embed/episode/{episode_id}?utm_source=generator&theme=0" 
        width="100%" 
        height="152" 
        frameBorder="0" 
        allowfullscreen="" 
        allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" 
        loading="lazy">
    </iframe>
    '''
    
    return embed_html


def youtube_embed_code(youtube_url):
    """
    Convert YouTube URL to embed HTML
    Supports: youtube.com/watch?v=ID or youtu.be/ID
    """
    if not youtube_url:
        return None
    
    # Extract video ID
    try:
        if 'youtu.be' in youtube_url:
            video_id = youtube_url.split('/')[-1].split('?')[0]
        elif 'youtube.com' in youtube_url:
            video_id = youtube_url.split('v=')[1].split('&')[0]
        else:
            return None
    except:
        return None
    
    embed_html = f'''
    <iframe 
        width="100%" 
        height="315" 
        src="https://www.youtube.com/embed/{video_id}" 
        frameborder="0" 
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
        allowfullscreen>
    </iframe>
    '''
    
    return embed_html


def parse_json_field(json_string):
    """
    Safely parse JSON string from database
    Returns list or dict, or empty list if invalid
    """
    if not json_string:
        return []
    
    try:
        return json.loads(json_string)
    except:
        return []


def format_duration(duration_str):
    """
    Format duration string for display
    Input: "15:23" or "00:15:23"
    Output: "15 min 23 sec"
    """
    if not duration_str:
        return "Unknown"
    
    parts = duration_str.split(':')
    
    if len(parts) == 2:  # MM:SS
        minutes, seconds = parts
        return f"{int(minutes)} min {int(seconds)} sec"
    elif len(parts) == 3:  # HH:MM:SS
        hours, minutes, seconds = parts
        if int(hours) > 0:
            return f"{int(hours)} hr {int(minutes)} min"
        else:
            return f"{int(minutes)} min {int(seconds)} sec"
    
    return duration_str
