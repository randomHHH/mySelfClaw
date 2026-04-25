import requests
import base64
import os

api_key = "sk-Api-8yIRlbdZBQctU4tGnx2MPWTIbipsZd3QH2YTo5oA"
url = "https://api.minimaxi.com/v1/image_generation"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "MiniMax-Image-01",
    "prompt": "小红书封面图，黄色背景，大字标题：问对5个问题，少花冤枉钱，副标题：面试育儿嫂必问的5个问题，简洁现代风格，适合家政/母婴话题",
    "resp_type": "base64",
    "prompt_review_model": "anonymous"
}

print("生成中...")
try:
    resp = requests.post(url, headers=headers, json=data, timeout=90)
    print("Status:", resp.status_code)
    print("Response:", resp.text[:500])
    if resp.status_code == 200:
        result = resp.json()
        if "data" in result and "image_base64" in result["data"]:
            img_data = base64.b64decode(result["data"]["image_base64"])
            out_path = r"C:\Users\Admin\.openclaw\workspace\cover_image.png"
            with open(out_path, "wb") as f:
                f.write(img_data)
            print(f"图片已保存: {out_path}")
        else:
            print("完整响应:", result)
except Exception as e:
    print("Error:", e)
