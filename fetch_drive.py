import urllib.request, os, json
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("MATON_API_KEY")

folder_id = "1aDw3CqUL9fkxSZUpAERxiWjjSsARzerb"

# Query to find subfolders in the main folder
req = urllib.request.Request(f"https://gateway.maton.ai/google-drive/drive/v3/files?q='{folder_id}'+in+parents&fields=files(id,name,mimeType)")
req.add_header('Authorization', f'Bearer {api_key}')
res = json.loads(urllib.request.urlopen(req).read())
folders = res.get('files', [])

for folder in folders:
    if folder['mimeType'] == 'application/vnd.google-apps.folder':
        with open('output.txt', 'a', encoding='utf-8') as f:
            f.write(f"Folder: {folder['name']} ({folder['id']})\n")
        
        # List files in this folder
        req2 = urllib.request.Request(f"https://gateway.maton.ai/google-drive/drive/v3/files?q='{folder['id']}'+in+parents&fields=files(id,name,mimeType,createdTime)&orderBy=createdTime+desc")
        req2.add_header('Authorization', f'Bearer {api_key}')
        res2 = json.loads(urllib.request.urlopen(req2).read())
        
        with open('output.txt', 'a', encoding='utf-8') as f:
            for file in res2.get('files', []):
                if file['mimeType'] != 'application/vnd.google-apps.folder':
                    f.write(f"  - {file['name']} ({file['id']}) [{file.get('createdTime')}]\n")
