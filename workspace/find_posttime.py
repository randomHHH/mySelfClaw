with open(r'C:\Users\Admin\.agents\skills\xhs-apis\scripts\runtime\spider_xhs_core\apis\xhs_creator_apis.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if any(k in line for k in ['postTime', 'post_time', 'scheduled', 'noteInfo']):
        print(f'{i+1}: {line.rstrip()}')
