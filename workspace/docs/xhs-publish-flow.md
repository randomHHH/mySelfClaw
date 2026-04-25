# 小红书发布流程说明文档

> 本文档详细记录了 Jarvis 小红书笔记一键发布的完整流程，包括工具链、子智能体分工、选题策略、操作步骤、Cookie 管理及常见问题排查。
> 适用对象：BOSS / 运营人员
> 最后更新：2026-04-16

---

## 一、整体架构

### 1.1 核心流程图

```
BOSS 提出需求
     ↓
Jarvis 调度决策
     ↓
┌──────────────────────────────────────────────────────┐
│  阶段一：选题分析（搜索 + 数据抓取）                     │
│   → xhs-apis 搜索热门内容                              │
│   → 分析爆款规律，确定内容方向                          │
└──────────────────────────────────────────────────────┘
     ↓
┌──────────────────────────────────────────────────────┐
│  阶段二：内容生成                                      │
│   → 图图（tutu）：撰写标题 + 正文文案                   │
│   → 画画（huahua）：生成封面图 / 内嵌图片                │
│   → 蒲公英（pugongying）：内容合规审核                  │
└──────────────────────────────────────────────────────┘
     ↓
┌──────────────────────────────────────────────────────┐
│  阶段三：发布上线                                      │
│   → 上传图片（xhs-apis upload_media）                  │
│   → 发布笔记（xhs-apis post_note）                      │
│   → 返回笔记链接给 BOSS                                 │
└──────────────────────────────────────────────────────┘
```

### 1.2 子智能体分工

| 智能体 | ID | 模型 | 职责 |
|--------|----|------|------|
| 图图 | tutu | MiniMax-M2.7 | 文案编辑：标题、正文、话题标签 |
| 画画 | huahua | image-01 | 图片制作：封面图、内嵌配图 |
| 蒲公英 | pugongying | MiniMax-M2.7 | 内容审核：发布前最终合规把关 |

### 1.3 工具链

| 工具 | 用途 |
|------|------|
| `xhs-apis`（Spider_XHS） | 小红书 API 封装，搜索/抓取/发布 |
| `image_generate` | MiniMax image-01 图片生成 |
| `browser` | 备用：浏览器自动化操作 |
| `sessions_spawn` | 并行调度子智能体 |

---

## 二、阶段一：选题分析

### 2.1 选题原则

**好选题的判断标准（优先级从高到低）：**

1. **高互动率**：收藏 > 点赞，有实用价值的内容更易传播
2. **低竞争度**：细分垂类 > 泛热门，避免红海赛道正面竞争
3. **时效性**：节日节点、季节变化、社会热点自带流量
4. **可执行性**：内容能被稳定复制生产，非偶发性爆款

**选题来源优先级：**
```
平台热搜榜 > 竞品爆款 > 评论区需求挖掘 > 行业趋势预判
```

### 2.2 搜索工具使用

**使用 xhs-apis 的 `search_note` 方法：**

```python
import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_pc_apis import XHS_PC_APIs

pc = XHS_PC_APIs()
r = pc.search_note(
    query='关键词',
    cookies_str='你的Cookie',
    sort_type_choice=2,  # 2=按热度排序
    note_type=2           # 2=图文笔记
)
data = r[2]['data']['items']
for item in data:
    print(item['note_card']['title'],
          item['note_card']['interact_info']['liked_count'],
          item['note_card']['user']['nickname'])
```

**sort_type_choice 参数说明：**

| 值 | 含义 |
|----|------|
| 0 | 综合排序（默认） |
| 1 | 最新 |
| 2 | **热度排序**（最常用） |
| 3 | 评论最多 |
| 4 | 收藏最多 |

### 2.3 分类 feed 拉取

**获取小红书全部分类：**

```python
r = pc.get_homefeed_all_channel(cookies_str='你的Cookie')
categories = r[2]['data']['categories']
for c in categories:
    print(c['name'], c['id'])
```

**按分类拉取推荐内容：**

```python
r = pc.get_homefeed_recommend(
    category='homefeed.household_product_v3',  # 从上一步获取的 category_id
    cursor_score='',
    refresh_type=0,
    note_index=0,
    cookies_str='你的Cookie'
)
```

### 2.4 竞品分析

**抓取指定博主的所有笔记：**

```python
r = pc.get_user_all_notes(
    user_url='https://www.xiaohongshu.com/user/profile/博主ID',
    cookies_str='你的Cookie'
)
```

**分析维度：**
- 标题结构（疑问句/数字/情绪词）
- 正文长度和格式
- 话题标签使用数量
- 封面图片风格
- 发布时间规律

### 2.5 选题记录模板

每次选题后记录到 `memory/YYYY-MM-DD.md`，格式：

```markdown
## 小红书选题

**方向：** [一句话描述]
**关键词：** [搜索用关键词]
**参考爆款：** [链接 + 爆款标题]
**差异化角度：** [为什么你能做得不一样]
**预估难度：** ⭐~⭐⭐⭐
**执行状态：** 待发布 / 已发布
```

---

## 三、阶段二：内容生成

### 3.1 文案生成（图图）

**调用方式：** `sessions_spawn` → `agentId: tutu`

**Prompt 模板：**

```
请为以下选题撰写小红书笔记文案：

**选题方向：** [从阶段一确定的选题]
**参考爆款标题：** [1-2个对标爆款]
**目标人群：** [如：25-35岁职场女性]
**内容要求：**
- 标题：带悬念/数字/情绪，15字以内，适合小红书风格
- 正文：开头抓人眼球，分点说明，结尾引导互动
- 话题标签：3-5个，格式 #标签名

请直接输出标题、正文、话题标签，不要解释。
```

**图图输出规范：**
- 标题：`【标题内容】` 格式
- 正文：Markdown 格式
- 标签：`#话题1 #话题2 #话题3` 格式

### 3.2 图片生成（画画）

**调用方式：** `image_generate` tool

**封面图 Prompt 模板：**

```
小红书封面图，高清摄影风格，[主体描述]，
背景[色系/场景描述]，
文字叠加：[主标题文案，大字体，居中]，
比例 3:4，色调[暖/冷]，干净简洁，电影感排版
```

**内嵌配图 Prompt 模板：**

```
[内容描述]，简洁插画风格，[色调要求]，
适合小红书图文笔记内嵌配图，比例 3:4
```

**图片保存路径：**

```
C:\Users\Admin\.openclaw\media\tool-image-generation\
```

文件名规范：`{日期}_{序号}_{选题关键词}.png`

### 3.3 内容审核（蒲公英）

**调用方式：** `sessions_spawn` → `agentId: pugongying`

**审核检查项：**

| 检查项 | 要求 |
|--------|------|
| 政治敏感 | 零容忍，一票否决 |
| 虚假宣传 | 不得含有绝对化用语（最好、第一等） |
| 违规词汇 | 无平台禁发词汇 |
| 图片合规 | 无水印、无版权争议 |
| 利益声明 | 推广需标注，真实体验不含软广套路 |
| 隐私保护 | 不泄露他人个人信息 |

**审核 Prompt 模板：**

```
请审核以下小红书文案和图片是否存在合规风险：

**标题：** [标题]
**正文：** [正文内容]
**话题标签：** [标签列表]
**图片张数：** [N张]

请逐项检查并给出结论：
1. 政治/社会敏感词检查 → 通过/不通过（附说明）
2. 虚假/夸大宣传检查 → 通过/不通过（附说明）
3. 平台规范检查（禁发词、诱导行为等）→ 通过/不通过（附说明）
4. 综合结论：可发布 / 需修改（修改建议）

不要输出其他内容，严格按格式回复。
```

---

## 四、阶段三：发布上线

### 4.1 Cookie 获取与管理

**获取步骤（浏览器手动操作）：**

1. 电脑端打开 Chrome / Edge
2. 登录小红书网页版：`https://www.xiaohongshu.com`
3. 按 F12 打开开发者工具 → 切换到 **Network** 标签
4. 刷新页面，随便点击一条笔记
5. 在 Network 请求列表中找到任意 API 请求（如 `api/sns.web.v2.feed/get`)
6. 点击该请求 → 复制 **Request Headers** 中的 `Cookie` 字段完整内容

**必须包含的字段：**

```
a1=...
web_session=...
access-token-creator.xiaohongshu.com=...
x-user-id-creator.xiaohongshu.com=...
```

**Cookie 有效期：** 约 2 小时，过期需重新获取

**存储方式：**
- 短期：每次调用前由 BOSS 提供
- 长期：加密存储在本地配置文件（待实现）

### 4.2 图片上传

**使用 xhs-apis upload_media（绕开 CLI bug，直接调 Python）：**

```python
import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis

img_path = r'C:\Users\Admin\.openclaw\media\tool-image-generation\封面图.png'
img_bytes = open(img_path, 'rb').read()

creator = XHS_Creator_Apis()

# 上传图片，获取 fileId
r = creator.upload_media(
    path_or_file=img_bytes,
    media_type='image',
    cookies='你的Cookie（dict格式）'
)
print(json.dumps(r, ensure_ascii=False, indent=2))
```

**注意：** 如果是发布多张图片，需要逐张上传，每张都会返回一个 `fileId`。

### 4.3 发布笔记

**完整发布脚本模板（Python）：**

```python
import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis

# ========== 配置区 ==========
COOKIES_STR = '你的Cookie字符串'
TITLE = '\u6807\u9898\u5185\u5bb9'  # Unicode 转义写中文
DESC = '\u6b63\u6587\u5185\u5bb9\uff0c\u652f\u6301\u6362\u884c\n\u7b2c\u4e8c\u6bb5\u5185\u5bb9'
TOPICS = ['#话题1', '#话题2', '#话题3']
IMG_PATH = r'C:\Users\Admin\.openclaw\media\tool-image-generation\封面图.png'
# ============================

# 1. 读取图片字节
img_bytes = open(IMG_PATH, 'rb').read()

# 2. 构造 noteInfo
note_info = {
    "title": TITLE,
    "desc": DESC,
    "postTime": None,
    "location": None,
    "type": 0,
    "media_type": "image",
    "topics": TOPICS,
    "images": [img_bytes]
}

# 3. 发布
creator = XHS_Creator_Apis()
result = creator.post_note(noteInfo=note_info, cookies_str=COOKIES_STR)
print(json.dumps(result, ensure_ascii=False, indent=2))

# 4. 解析结果
if result.get('code') == 0 or result.get('success') is True:
    note_id = result['data']['note_id']
    print(f'\u53d1\u5e03\u6210\u529f\uff01\u7b14\u8bb0ID: {note_id}')
    print(f'\u94fe\u63a5: https://www.xiaohongshu.com/explore/{note_id}')
else:
    print(f'\u53d1\u5e03\u5931\u8d25: {result}')
```

### 4.4 关于中文编码的重要说明

**⚠️ 强烈建议：所有中文内容使用 Unicode 转义，不要直接写中文**

**原因：** Python 文件编码问题（GBK vs UTF-8），Windows PowerShell 执行时容易报错。

**Unicode 在线转换工具：** https://tool.chinaz.com/tools/unicode.aspx

**常见转义对照：**

| 中文 | Unicode |
|------|---------|
| 你好 | \u4f60\u597d |
| 发布 | \u53d1\u5e03 |
| 成功 | \u6210\u529f |
| 标题 | \u6807\u9898 |
| 正文 | \u6b63\u6587 |

---

## 五、完整 Pipeline 调用示例

以下是一个完整的"一键发布"调用序列，Jarvis 实际执行时就是按此顺序操作：

```python
# ===== 伪代码，Jarvis 实际通过 sessions_spawn + tool 调用执行 =====

# 第一步：选题分析（Jarvis 直接调 xhs-apis）
topics = analyze_trending_topics(keyword='职场好物', cookies=cookie)
chosen = select_best_topic(topics)

# 第二步：并行生成文案和图片
tutu_result = spawn(tutu, prompt=f'选题：{chosen.topic}')
huahua_result = image_generate(prompt=chosen.cover_prompt, filename=chosen.img_name)

# 第三步：审核
pugongying_result = spawn(pugongying, prompt=f'文案：{tutu_result}\n图片：{huahua_result}')
if not pugongying_result.approved:
    # 退回调教图图/画画重新生成
    ...

# 第四步：发布
post_result = post_note(
    title=tutu_result.title,
    desc=tutu_result.body,
    topics=tutu_result.tags,
    image_path=huahua_result.path,
    cookies=cookie
)

# 第五步：返回结果
return f"笔记已发布！\n链接：{post_result.url}"
```

---

## 六、常见问题与解决方案

### Q1：xhs-apis CLI 的 upload_media 报错

**症状：**
```
upload_media() got unexpected keyword argument 'cookies_str'
```

**原因：** CLI 参数名和底层 API 签名不一致，有 bug。

**解决方案：** 绕过 CLI，直接写 Python 脚本调用 `XHS_Creator_Apis` 类。参见 4.2 节。

---

### Q2：get_homefeed_recommend 返回 0 条

**症状：** 调用返回成功但 `items` 为空。

**原因：** 传入的 `category` 参数值错误，常见错误是传了 `'homefeed_recommend'`。

**解决方案：** 先调用 `get_homefeed_all_channel` 获取正确的分类 ID（格式如 `homefeed.household_product_v3`）。

---

### Q3：Python 文件含中文导致 SyntaxError

**症状：** `SyntaxError: invalid syntax` 或文件读取后内容乱码。

**原因：** 文件保存编码和系统默认编码不一致（Windows 常用 GBK，代码通常 UTF-8）。

**解决方案：**
1. 中文内容全部用 Unicode 转义 `\uXXXX` 写法
2. 或在文件头部加 `# -*- coding: utf-8 -*-` 并确保编辑器用 UTF-8 保存

---

### Q4：Cookie 过期

**症状：** API 返回 `401 Unauthorized` 或 `access-token` 相关错误。

**原因：** Cookie 有效期约 2 小时。

**解决方案：** 重新按 4.1 节步骤获取新 Cookie。

---

### Q5：search_note 返回结构找不到数据

**症状：** 取不到笔记列表。

**原因：** 返回格式是 `[ok, msg, {'data': {'items': [...]}}]`，数据嵌套在第三层。

**正确取法：**
```python
r = pc.search_note(query='关键词', cookies_str=cookie)
items = r[2]['data']['items']  # 注意是 r[2]，不是 r
```

---

### Q6：图片比例问题

**症状：** 生成的封面比例不对，被平台裁剪。

**原因：** 小红书封面推荐 3:4 竖图。

**解决方案：** 生成时指定 `aspect_ratio: "3:4"` 或 `size: "1536x2048"`。

---

## 七、配置文件与路径速查

| 项目 | 路径 |
|------|------|
| 图片输出目录 | `C:\Users\Admin\.openclaw\media\tool-image-generation\` |
| xhs-apis 运行时 | `C:\Users\Admin\.agents\skills\xhs-apis\scripts\runtime\spider_xhs_core` |
| xhs-apis CLI 入口 | `C:\Users\Admin\.agents\skills\xhs-apis\scripts\xhs_api_tool.py` |
| xhs-apis API 索引 | `C:\Users\Admin\.agents\skills\xhs-apis\references\api-index.md` |
| 飞书 Cookie 存储 | `C:\Users\Admin\.openclaw\workspace\MEMORY.md` |
| 日常记录 | `C:\Users\Admin\.openclaw\workspace\memory\YYYY-MM-DD.md` |

---

## 八、提效建议（未来优化方向）

1. **选题库建设**：定期抓取垂类爆款，建立结构化选题库，避免重复搜索
2. **文案模板库**：按行业/产品类型固化文案结构，图图生成时直接套用
3. **Cookie 自动刷新**：实现 Cookie 有效期监控 + 自动续期机制
4. **发布排程**：接入 lark-calendar，支持定时发布
5. **数据复盘**：发布后自动抓取阅读/点赞/收藏数据，评估 ROI
6. **多账号管理**：支持切换不同小红书账号发布

---

_文档由 Jarvis 整理，供内部运营使用。如有流程变更，及时更新本文档。_
