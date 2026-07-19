# api/health.py
import os

def handler(request):
    # اقرأ النص من الملف المنفصل
    current_dir = os.path.dirname(os.path.abspath(__file__))
    txt_path = os.path.join(current_dir, "zbi.txt")
    
    with open(txt_path, "r", encoding="utf-8") as f:
        code = f.read()
    
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "text/plain; charset=utf-8",
            "Access-Control-Allow-Origin": "*"
        },
        "body": code
    }