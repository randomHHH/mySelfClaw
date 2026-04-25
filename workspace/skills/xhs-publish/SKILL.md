---
name: xhs-publish
description: 小红书笔记一键发布。当用户要求发布小红书笔记、发布到小红书、小红书发布时触发。完整流程：分析选题→生成图片→上传→发布→返回链接。
---

# 小红书笔记发布流程

## 核心流程

```
分析选题（xhs-apis 搜索）→ 生成内容（图图写文案/画画出图）→ 蒲公英审核 → 上传图片 → 发布笔记 → 返回链接
```

## 第一步：选题分析（xhs-apis）

### 获取分类 ID
先调用 `get_homefeed_all_channel` 获取小红书分类列表，找到对应类目的 `category_id`：

```python
pc = XHS_Apis()
r = pc.get_homefeed_all_channel(cookies_str=cookies_str)
categories = r[2]['data']['categories']
# 找对应的 id，如 'homefeed.household_product_v3'（家居）
```

### 拉首页推荐
用 `category_id` 调用 `get_homefeed_recommend`：
```python
r = pc.get_homefeed_recommend(
    category='homefeed.household_product_v3',
    cursor_score='', refresh_type=0, note_index=0,
    cookies_str=cookies_str
)
```

### 用搜索替代首页
也可以直接搜索，按热度排序：
```python
r = pc.search_note(query='关键词', cookies_str=cookies_str,
                    sort_type_choice=2, note_type=2)
```
返回格式：`[ok, msg, {'data': {'items': [...]}}]`，需注意 `r[2]['data']['items']`。

## 第二步：准备内容

- 文案：由图图（tutu）生成，或直接使用用户提供的内容
- 封面图：由画画（huahua）生成，保存路径：`C:\Users\Admin\.openclaw\media\tool-image-generation\`

## 第三步：发布笔记

### 环境要求
- Python：`D:\ProgramData\miniconda3\python.exe`
- 运行时路径：`C:\Users\Admin\.agents\skills\xhs-apis\scripts\runtime\spider_xhs_core`
- 必须先 `os.chdir()` 到运行时路径再 import

### 重要：中文处理
**不要直接在 Python 文件里写中文字符串**，会导致文件编码问题（GBK vs UTF-8）。
正确做法：用 Unicode 转义，或用 Python 的 `open(file, 'rb').read()` 读入字节。

**错误写法：**
```python
title = "花5000请的保姆..."
desc = "用了三个月真实反馈..."
```

**正确写法：**
```python
title = '\u82b15000\u8bf7\u7684\u4fdd\u59c6\uff0c\u7528\u4e86\u4e09\u4e2a\u6708\u771f\u5b9e\u53cd\u9988'
desc = ('\u82b15000\u8bf7\u7684\u4fdd\u59c6...\n...')
```

或者把所有文案写在单独的 JSON 文件里，运行时读入。

### 发布脚本模板
```python
import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis

img_path = '图片路径'
img_bytes = open(img_path, 'rb').read()

note_info = {
    "title": "标题",
    "desc": "正文内容",
    "postTime": None,
    "location": None,
    "type": 0,
    "media_type": "image",
    "topics": ["话题1", "话题2"],
    "images": [img_bytes]  # 必须是字节，不是 fileId！
}

api = XHS_Creator_Apis()
result = api.post_note(noteInfo=note_info, cookies_str='Cookie字符串')
print(json.dumps(result, ensure_ascii=False, indent=2))
```

## 已知问题与解决方案

### 1. xhs-apis CLI 对 upload_media 的 cookies_str 有 bug
- 症状：`upload_media() got unexpected keyword argument 'cookies_str'`
- 原因：签名是 `(self, path_or_file, media_type, cookies)`，CLI 传了错误的参数名
- 解决：绕过 CLI，直接写 Python 脚本调用 `XHS_Creator_Apis` 类

### 2. get_homefeed_recommend 返回 0 条
- 原因：传入的 `category` 参数值错误
- 解决：先调用 `get_homefeed_all_channel` 获取正确的 category ID，再用正确的 ID 调用

### 3. 中文 Python 文件编码问题
- 症状：`SyntaxError: invalid syntax` 或乱码
- 原因：文件保存时使用了 GBK 编码而非 UTF-8
- 解决：中文内容用 Unicode 转义 `\uXXXX`，不要直接在文件里写中文

### 4. search_note 返回结构嵌套
- 格式：`[ok, msg, {'data': {'items': [...]}}]`
- 取数据：`r[2]['data']['items']`

## Cookie 管理

- Cookie 来源：浏览器开发者工具 → Network → 任意小红书 API 请求 → 复制 `Cookie` 请求头
- 必须包含：`web_session`、`access-token-creator.xiaohongshu.com`、`x-user-id-creator.xiaohongshu.com`
- 有效期：约 2 小时，过期需重新提供
- 图片路径：`C:\Users\Admin\.openclaw\media\tool-image-generation\`

## 踩坑记录

- 2026-04-14：Python 文件写中文导致编码错误，改用 Unicode 转义解决
- 2026-04-14：get_homefeed_recommend 传入 'homefeed_recommend' 错误，需用实际分类 ID
- 2026-04-14：xhs-apis CLI upload_media 有 bug，需直接调 Python API
