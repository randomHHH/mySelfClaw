import sys, re
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
from apis.xhs_creator_apis import XHS_Creator_Apis

with open('C:/Users/Admin/.openclaw/workspace/post_xhs.py', 'r') as f:
    content = f.read()

m = re.search(r'cookies_str = "(.+?)"', content)
if not m:
    print('Cookie not found')
    sys.exit(1)

cookies_str = m.group(1)
cookies = dict(item.strip().split('=', 1) for item in cookies_str.split(';') if '=' in item)
print(f'Cookie 长度: {len(cookies_str)}, keys数: {len(cookies)}')

api = XHS_Creator_Apis()
# 测试 user_self_info
ok, msg, data = api.get_user_self_info(cookies_str)
print(f'get_user_self_info ok={ok} msg={msg}')
print(f'data keys: {list(data.keys()) if isinstance(data, dict) else type(data)}')
if isinstance(data, dict):
    for k, v in list(data.items())[:5]:
        print(f'  {k}: {str(v)[:100]}')
