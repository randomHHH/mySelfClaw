import json, sys
sys.stdout.reconfigure(encoding='utf-8')
items = json.load(open('C:/Users/Admin/.openclaw/workspace/homefeed_jiaye.json', encoding='utf-8'))
for i, item in enumerate(items, 1):
    print(f'[{i}][{item["query"]}] {item["title"]}')
    print(f'    赞:{item["likes"]} 收藏:{item["collected"]} | @{item["nick"]}')
    print()
