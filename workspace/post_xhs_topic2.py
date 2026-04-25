import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis

cookies_str = 'ets=1775193987547; a1=19d51ce9a5afibh1xrbju7zf7p3p0jns4wkxaj5lr50000979331; webId=1ab333c4f1b0761b24a6aca031392027; gid=yjf2ySd02d4Jyjf2ySdj0EV220i3DxyCFDV7T1FWuiWUqC28U8VIM0888jWjqqy8SSj0WDWY; customerClientId=936237510129415; web_session=040069b7514e966416112debe13b4b95f2dc9e; id_token=VjEAAOCt5aWfnW/R6x/YYCfKyRrfOSeApKKNt0vnzmlnxWx+euhV9s+JxMSuODnRs4ypRYG9oWstIMuyW57dialFUfjD74fKABdreA6nXyZ0mJPY86i54VlyUw2Y3CbPUQyVupHU; x-user-id-creator.xiaohongshu.com=66250dde000000000d024647; customer-sso-sid=68c517628109406761451529ucd5phj1svfqllck; access-token-creator.xiaohongshu.com=customer.creator.AT-68c517628109406761418760lsiobvlhemw8o89b; galaxy_creator_session_id=4iDdjtfjIwbY4tt31vTpypIJ6MbZ108NN30q; galaxy.creator.beaker.session.id=1776057623918014056834; webBuild=6.5.1; xsecappid=xhs-pc-web; loadts=1776133404878; acw_tc=0a4a7b8917761334048828488e1aefb449c1859323ca539a8ae4175c4a3937; websectiga=29098a4cf41f76ee3f8db19051aaa60c0fc7c5e305572fec762da32d457d76ae; sec_poison_id=f0a36795-f759-4ab6-8532-eaf85abd7f5e; unread=%7B%22ub%22%3A%2269d8c427000000001e00e65b%22%2C%22ue%22%3A%2269cb9a06000000001a028d08%22%2C%22uc%22%3A22%7D'

img_path = 'C:/Users/Admin/.openclaw/media/tool-image-generation/jiaye_topic2---b94d5574-9bb9-4ad0-960c-d5321d9f6231.png'
img_bytes = open(img_path, 'rb').read()

title = '\u82b15000\u8bf7\u7684\u4fdd\u59c6\uff0c\u7528\u4e86\u4e09\u4e2a\u6708\u771f\u5b9e\u53cd\u9988\uff1f'

desc = (
    '\u82b15000\u8bf7\u7684\u4fdd\u59c6\uff0c\u7528\u4e86\u4e09\u4e2a\u6708\u771f\u5b9e\u53cd\u9988\n\n'
    '\u8bf7\u4e86\u4e09\u4e2a\u6708\uff0c\u8bf4\u8bf4\u771f\u5b9e\u611f\u53d7\n\n'
    '\u4ef7\u683c\uff1a\n'
    '\u5750\u6807\u4e00\u7ebf\u57ce\u5e02\uff0c\u767d\u73ed\u4fdd\u59c6\uff0c5000/\u6708\n'
    '\u5305\u4e24\u9910+\u7b80\u5355\u5bb6\u52a1+\u63a5\u5a03\u653e\u5b66\n\n'
    '\u7528\u4e86\u4e09\u4e2a\u6708\u7684\u611f\u53d7\uff1a\n'
    '\u771f\u9999\uff0c\u65e9\u51fa\u665a\u5f52\u4e0d\u7528\u8d76\u7740\u505a\u996d\n'
    '\u63a5\u5a03\u653e\u5b66\u8fd9\u70b9\u592a\u503c\u4e86\uff0c\u7701\u4e86\u6211\u592a\u591a\u7cbe\u529b\n'
    '\u5bb6\u91cc\u6bcf\u5929\u90fd\u6574\u6574\u9f50\u9f50\uff0c\u5fc3\u60c5\u90fd\u597d\u5f88\u591a\n'
    '\u552f\u4e00\u5efa\u8bae\uff1a\u9762\u8bd5\u65f6\u4e00\u5b9a\u8981\u8bd5\u5de5\uff01\n\n'
    '\u627e\u4fdd\u59c6\u7684\u771f\u5fc3\u8bdd\uff1a\n'
    '\u522b\u53ea\u770b\u4ef7\u683c\uff0c\u8bd5\u7528\u671f\u4e09\u5929\u5f88\u5173\u952e\n'
    '\u613f\u610f\u6c9f\u901a\u3001\u773c\u91cc\u6709\u6d3b\u7684\u963f\u59e0\u6bd4\u4ec0\u4e48\u90fd\u5f3a\n\n'
    '\u8bf7\u4e86\u4fdd\u59c6\u4e4b\u540e\u6211\u624d\u53d1\u73b0\u2014\u2014\u4e0d\u662f\u8bf7\u4e0d\u8d77\uff0c\u662f\u4ee5\u524d\u89c9\u5f97\u201c\u6ca1\u5fc5\u8981\u201d\n\n'
    '\u8bc4\u8bba\u533a\u8bf4\u8bf4\uff0c\u4f60\u4eec\u8bf7\u4fdd\u59c6\u8e0e\u8fc7\u4ec0\u4e48\u5751\uff1f'
)

note_info = {
    "title": title,
    "desc": desc,
    "postTime": None,
    "location": None,
    "type": 0,
    "media_type": "image",
    "topics": ["\u5bb6\u653f\u4fdd\u59c6", "\u627e\u4fdd\u59c6\u653b\u7565", "\u4fdd\u59c6\u771f\u5b9e\u53cd\u9988", "\u5929\u9e4f\u5230\u5bb6", "\u4f4f\u5bb6\u4fdd\u59c6"],
    "images": [img_bytes]
}

api = XHS_Creator_Apis()
result = api.post_note(noteInfo=note_info, cookies_str=cookies_str)
print(json.dumps(result, ensure_ascii=False, indent=2))
