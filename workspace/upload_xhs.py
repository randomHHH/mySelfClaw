import sys, os, json
sys.path.insert(0, 'C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')
os.chdir('C:/Users/Admin/.agents/skills/xhs-apis/scripts/runtime/spider_xhs_core')

from apis.xhs_creator_apis import XHS_Creator_Apis
from xhs_utils.cookie_util import trans_cookies

cookies_str = "ets=1775193987547; a1=19d51ce9a5afibh1xrbju7zf7p3p0jns4wkxaj5lr50000979331; webId=1ab333c4f1b0761b24a6aca031392027; gid=yjf2ySd02d4Jyjf2ySdj0EV220i3DxyCFDV7T1FWuiWUqC28U8VIM0888jWjqqy8SSj0WDWY; customerClientId=936237510129415; web_session=040069b7514e966416112debe13b4b95f2dc9e; id_token=VjEAAOCt5aWfnW/R6x/YYCfKyRrfOSeApKKNt0vnzmlnxWx+euhV9s+JxMSuODnRs4ypRYG9oWstIMuyW57dialFUfjD74fKABdreA6nXyZ0mJPY86i54VlyUw2Y3CbPUQyVupHU; x-user-id-creator.xiaohongshu.com=66250dde000000000d024647; customer-sso-sid=68c517628109406761451529ucd5phj1svfqllck; access-token-creator.xiaohongshu.com=customer.creator.AT-68c517628109406761418760lsiobvlhemw8o89b; galaxy_creator_session_id=4iDdjtfjIwbY4tt31vTpypIJ6MbZ108NN30q; galaxy.creator.beaker.session.id=1776057623918014056834; webBuild=6.5.1; xsecappid=xhs-pc-web; loadts=1776133404878; acw_tc=0a4a7b8917761334048828488e1aefb449c1859323ca539a8ae4175c4a3937; websectiga=29098a4cf41f76ee3f8db19051aaa60c0fc7c5e305572fec762da32d457d76ae; sec_poison_id=f0a36795-f759-4ab6-8532-eaf85abd7f5e; unread=%7B%22ub%22%3A%2269d8c427000000001e00e65b%22%2C%22ue%22%3A%2269cb9a06000000001a028d08%22%2C%22uc%22%3A25%7D"

img_path = "C:/Users/Admin/.openclaw/media/tool-image-generation/image-1---784d58c2-985c-4b15-ac08-1ba4e4269d21.png"
img_bytes = open(img_path, 'rb').read()
cookies = trans_cookies(cookies_str)

api = XHS_Creator_Apis()
result = api.upload_media(path_or_file=img_bytes, media_type="image", cookies=cookies)
print(json.dumps(result, ensure_ascii=False, indent=2))
