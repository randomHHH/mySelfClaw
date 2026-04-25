import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis
from xhs_utils.cookie_util import trans_cookies

cookies_str = "ets=1775193987547; a1=19d51ce9a5afibh1xrbju7zf7p3p0jns4wkxaj5lr50000979331; webId=1ab333c4f1b0761b24a6aca031392027; gid=yjf2ySd02d4Jyjf2ySdj0EV220i3DxyCFDV7T1FWuiWUqC28U8VIM0888jWjqqy8SSj0WDWY; customerClientId=936237510129415; abRequestId=1ab333c4f1b0761b24a6aca031392027; web_session=040069b7514e966416112debe13b4b95f2dc9e; id_token=VjEAAOCt5aWfnW/R6x/YYCfKyRrfOSeApKKNt0vnzmlnxWx+euhV9s+JxMSuODnRs4ypRYG9oWstIMuyW57dialFUfjD74fKABdreA6nXyZ0mJPY86i54VlyUw2Y3CbPUQyVupHU; webBuild=6.6.0; unread={%22ub%22:%2269c13937000000002100753d%22%2C%22ue%22:%2269dcc7fa000000002103a559%22%2C%22uc%22:25}; acw_tc=0a0d068317762401726338194e410b128b216a20352b2e888d42888478ef03; customer-sso-sid=68c517628894599797571586980unzukflidhvwy; x-user-id-creator.xiaohongshu.com=608a22530000000001008f5a; access-token-creator.xiaohongshu.com=customer.creator.AT-68c517628894599797555203ileecgeijk9h3gu3; galaxy_creator_session_id=2GW8ZFIl67XZC1Cw1bhI9rXIGrhuKE2fzYHX; galaxy.creator.beaker.session.id=1776240440156047000747; xsecappid=xhs-pc-web; loadts=1776240456550; websectiga=7750c37de43b7be9de8ed9ff8ea0e576519e8cd2157322eb972ecb429a7735d4; sec_poison_id=e3e280c3-e222-4976-bb22-d24610637267"

img_path = "C:/Users/Admin/.openclaw/media/tool-image-generation/image-1---784d58c2-985c-4b15-ac08-1ba4e4269d21.png"
img_bytes = open(img_path, 'rb').read()

note_info = {
    "title": "用了这个AI工作流后，我每天多出2小时🤖",
    "desc": "🤖 用AI工具后，我每天多出2小时\n\n以前每天被重复工作填满，现在用AI帮我打工，真香了 ✅\n\n我的AI工作流：\n🔹 写文案 → AI 起草，我改\n🔹 做数据 → AI 整理，我分析\n🔹 回邮件 → AI 草稿，我审批\n🔹 写代码 → AI 先写，我 review\n\n用了3个月的变化：\n以前加班到8点，现在6点准时撤 📅\n\n关键是找到自己最高频的重复动作，让AI接管那些「不用动脑但耗时间」的部分。\n\n你们平时最费时间的重复工作是什么？评论区来聊聊 👇",
    "postTime": None,
    "location": None,
    "type": 0,
    "media_type": "image",
    "topics": ["AI工具", "效率神器", "职场干货", "打工人必备"],
    "images": [img_bytes]
}

api = XHS_Creator_Apis()
result = api.post_note(noteInfo=note_info, cookies_str=cookies_str)
print(json.dumps(result, ensure_ascii=False, indent=2))
