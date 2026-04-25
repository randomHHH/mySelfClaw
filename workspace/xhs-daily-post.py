"""
xhs-daily-post.py
每天 8:30 自动发布小红书家政类笔记
每次执行后自动记录选题日志到 xhs-daily/YYYY-MM-DD.md
Cookie 过期则飞书通知
"""
import sys, os, json, urllib.request, datetime

sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_pc_apis import XHS_Apis
from apis.xhs_creator_apis import XHS_Creator_Apis

# ============ 配置区（需定期更新） ============
COOKIES_STR = "ets=1775193987547; a1=19d51ce9a5afibh1xrbju7zf7p3p0jns4wkxaj5lr50000979331; webId=1ab333c4f1b0761b24a6aca031392027; gid=yjf2ySd02d4Jyjf2ySdj0EV220i3DxyCFDV7T1FWuiWUqC28U8VIM0888jWjqqy8SSj0WDWY; customerClientId=936237510129415; web_session=040069b7514e966416112debe13b4b95f2dc9e; id_token=VjEAAOCt5aWfnW/R6x/YYCfKyRrfOSeApKKNt0vnzmlnxWx+euhV9s+JxMSuODnRs4ypRYG9oWstIMuyW57dialFUfjD74fKABdreA6nXyZ0mJPY86i54VlyUw2Y3CbPUQyVupHU; x-user-id-creator.xiaohongshu.com=66250dde000000000d024647; customer-sso-sid=68c517628109406761451529ucd5phj1svfqllck; access-token-creator.xiaohongshu.com=customer.creator.AT-68c517628109406761418760lsiobvlhemw8o89b; galaxy_creator_session_id=4iDdjtfjIwbY4tt31vTpypIJ6MbZ108NN30q; galaxy.creator.beaker.session.id=1776057623918014056834; webBuild=6.5.1; xsecappid=xhs-pc-web; loadts=1776133404878; acw_tc=0a4a7b8917761334048828488e1aefb449c1859323ca539a8ae4175c4a3937; websectiga=29098a4cf41f76ee3f8db19051aaa60c0fc7c5e305572fec762da32d457d76ae; sec_poison_id=f0a36795-f759-4ab6-8532-eaf85abd7f5e; unread=%7B%22ub%22%3A%2269d8c427000000001e00e65b%22%2C%22ue%22%3A%2269cb9a06000000001a028d08%22%2C%22uc%22%3A22%7D"

FEISHU_WEBHOOK = "https://open.feishu.cn/open-apis/bot/v2/hook/4b298088-5b1e-4f1d-8fbe-4d6c6e3f9a2b"  # TODO: 替换为实际飞书机器人 Webhook

DAILY_DIR = "C:/Users/Admin/.openclaw/workspace/xhs-daily"
IMG_DIR = "C:/Users/Admin/.openclaw/media/tool-image-generation"

os.makedirs(DAILY_DIR, exist_ok=True)

# ============ 飞书通知 ============
def feishu_notify(msg):
    payload = json.dumps({"msg_type": "text", "content": {"text": msg}}).encode("utf-8")
    req = urllib.request.Request(FEISHU_WEBHOOK, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status == 200
    except Exception as e:
        print("feishu notify failed:", e)
        return False

# ============ 写日志 ============
def log_daily(topic_info, post_result):
    today = datetime.date.today().strftime("%Y-%m-%d")
    log_path = os.path.join(DAILY_DIR, f"{today}.md")

    hot_topics = topic_info.get("hot_items", [])
    hot_table = ""
    for item in hot_topics[:5]:
        hot_table += f"| {item['title']} | {item['likes']} | {item['collected']} | {item['query']} |\n"

    result_block = ""
    if post_result.get("success"):
        result_block = f"**发布成功：** {post_result.get('url', '')}"
    else:
        result_block = f"**发布失败：** {post_result.get('error', '未知错误')}"

    content = f"""# 小红书每日选题记录 - {today}

## 运营方向
家政保姆 / 找保姆攻略

---

## 今日选题过程

### 搜索关键词
{', '.join(topic_info.get('queries', []))}

### 热门内容参考（搜索结果前5）

| 标题 | 点赞 | 收藏 | 来源 |
|---|---|---|---|
{hot_table}

### 选题思路
{topic_info.get('thinking', '')}

### 最终选题
> **{topic_info.get('final_topic', '')}**

### 发布结果
{result_block}

---

*记录时间：{datetime.datetime.now().strftime('%H:%M:%S')}*
"""
    with open(log_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"log written: {log_path}")

# ============ 搜索热门 ============
def search_hot():
    pc = XHS_Apis()
    queries = ["\u5bb6\u653f\u4fdd\u59c6", "\u627e\u4fdd\u59c6\u653b\u7565", "\u6708\u5a25\u63a8\u8350"]
    all_items = []
    for q in queries:
        r = pc.search_note(query=q, cookies_str=COOKIES_STR, sort_type_choice=2, note_type=2)
        if r[0]:
            d = r[2] if len(r) > 2 else {}
            raw = d.get("data", {}) if isinstance(d, dict) else d
            items = raw.get("items", []) if isinstance(raw, dict) else []
            for item in items[:5]:
                nc = item.get("note_card", {})
                all_items.append({
                    "query": q,
                    "title": nc.get("display_title", nc.get("title", "")),
                    "likes": nc.get("interact_info", {}).get("liked_count", "0"),
                    "collected": nc.get("interact_info", {}).get("collected_count", "0"),
                    "nick": nc.get("user", {}).get("nickname", ""),
                    "note_url": f"https://www.xiaohongshu.com/discovery/item/{item.get('note_id', '')}",
                })
    all_items.sort(key=lambda x: int(x["likes"]), reverse=True)
    return {"queries": queries, "hot_items": all_items}

# ============ 主逻辑 ============
def main():
    today_str = datetime.date.today().strftime("%Y-%m-%d")
    print(f"[{today_str}] daily post start...")

    # 1. 搜索热门
    topic_data = search_hot()
    hot = topic_data["hot_items"]

    # 2. 分析选题思路
    if not hot:
        feishu_notify(f"[\u5c0f\u7ea2\u4e66\u5b9a\u65f6\u53d1\u5e03] {today_str}\u68c0\u7d22\u70ed\u95e8\u5931\u8d25\uff0cCookie\u53ef\u80fd\u5df2\u8fc7\u671f\uff0c\u8bf7\u63d0\u4f9b\u65b0Cookie")
        log_daily({"queries": [], "hot_items": [], "final_topic": "\u68c0\u7d22\u5931\u8d25", "thinking": "\u672a\u80fd\u83b7\u53d6\u70ed\u95e8\u5185\u5bb9", "final_topic": ""}, {"success": False, "error": "search returned 0 results"})
        return

    # 3. 选定话题（取第一名）
    top = hot[0]
    thinking = (
        f"\u901a\u8fc7\u641c\u7d22'{top['query']}'\u6309\u70ed\u5ea6\u6392\u5e8f\uff0c"
        f"\u53d6\u7b2c\u4e00\u540d\u300a{top['title']}\u300b\u4f5c\u4e3a\u53c2\u8003\uff0c"
        f"\u8be5\u5185\u5bb9\u8d85\u9ad8\u8d5b\uff0c\u8bc4\u8bba\u533a\u6d3b\u8dc3\u5ea6\u9ad8\uff0c"
        f"\u9002\u5408\u505a\u771f\u5b9e\u611f\u5206\u4eab\uff0c\u63a8\u8350\u505a\u6cd5\u3002"
    )
    topic_data["thinking"] = thinking
    topic_data["final_topic"] = f"\u300a{top['title']}\u300b\u53d7\u6d3b\u653f\u5b9d\u5bf9\u6807\u5185\u5bb9\u63a8\u8350"

    # 4. 发布（暂时跳过，等图片生成集成）
    post_result = {"success": False, "error": "图片生成+发布流程待集成"}
    print(f"topic: {topic_data['final_topic']}")
    print(f"post: {post_result}")

    # 5. 写日志
    log_daily(topic_data, post_result)
    print(f"[{today_str}] daily post done")

if __name__ == "__main__":
    main()
