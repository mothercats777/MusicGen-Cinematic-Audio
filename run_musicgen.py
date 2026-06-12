import requests

# رابط تشغيل موديل MusicGen من Meta لتوليد الألحان والموسيقى التصويرية من النصوص
API_URL = "https://api-inference.huggingface.co/models/facebook/musicgen-large"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_music(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("موسيقار الأستوديو MusicGen جاهز لتأليف الألحان التصويرية!")
