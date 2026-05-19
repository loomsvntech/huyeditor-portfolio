import json
import re

new_videos = [
    {
        "id": "1-mdrObwTA40N0i9gQS6We68wFC0gQTPl",
        "name": "OC_Tránh thai thế hệ mới không lo tăng cân_ver2.mp4",
        "link": "https://drive.google.com/file/d/1-mdrObwTA40N0i9gQS6We68wFC0gQTPl/view?usp=drivesdk",
        "thumbnail": ""
    },
    {
        "id": "1j-rY38YZd_sfojx9ox8l7ngS3jF_Uunl",
        "name": "OC_Tránh thai thế hệ mới không lo tăng cân.mp4",
        "link": "https://drive.google.com/file/d/1j-rY38YZd_sfojx9ox8l7ngS3jF_Uunl/view?usp=drivesdk",
        "thumbnail": ""
    }
]

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Since videosData is massive but we know its format, let's extract the JSON substring
match = re.search(r'const videosData = (\[.*?\]);', text, flags=re.DOTALL)
if match:
    data_str = match.group(1)
    data = json.loads(data_str)
    
    # Update Short video category
    for cat in data:
        if cat['category'] == 'Short video':
            # prepend the new videos (since they are newest)
            cat['videos'] = new_videos + cat['videos']
            
    new_data_str = json.dumps(data)
    
    new_text = text[:match.start(1)] + new_data_str + text[match.end(1):]
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_text)
    
    # Also update videos.json for backup
    with open('videos.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print("Successfully updated index.html and videos.json")
else:
    print("Could not find videosData inside index.html")
