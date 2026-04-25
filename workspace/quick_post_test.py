import sys, re, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis

with open('C:/Users/Admin/.openclaw/workspace/post_xhs.py', 'r') as f:
    content = f.read()

m = re.search(r'cookies_str = "(.+?)"', content)
cookies_str = m.group(1)

img_path = r'C:\Users\Admin\.openclaw\media\tool-image-generation\jiaye_topic2_v6---4e332d46-b011-4c3f-b907-cdf1d5aec9b9.png'
img_bytes = open(img_path, 'rb').read()

note_info = {
    "title": "家政阿姨不会告诉你的5个秘密，看完少走弯路",
    "desc": "找家政阿姨怕被坑？这5点一定要知道👇\n\n1️⃣ 预约时间要提前至少3天，别等到前一天才想起来\n\n2️⃣ 验收时带手电筒，照一下角落、门框顶部，阿姨有没有糊弄一眼就知道\n\n3️⃣ 清洁剂不是越多越好，有些阿姨图省事直接上强酸，伤了家具你还不知道\n\n4️⃣ 全屋 vs 计时价格差不多，但全屋更不容易被磨洋工\n\n5️⃣ 找阿姨前先在小区业主群问问，好的阿姨比中介靠谱得多\n\n有其他问题评论区见～",
    "postTime": None,
    "location": None,
    "type": 0,
    "media_type": "image",
    "topics": ["家政", "保洁", "生活技巧", "必坑指南"],
    "images": [img_bytes]
}

api = XHS_Creator_Apis()
result = api.post_note(noteInfo=note_info, cookies_str=cookies_str)
print('result:', json.dumps(result, ensure_ascii=False, indent=2))
