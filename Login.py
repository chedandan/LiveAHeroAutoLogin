import os, random, requests

with open("UA.txt", "r") as f:
    lines = f.readlines()
    UA = lines[0].strip()

base_url = "https://gateway.live-a-hero.jp"

HEADER_GET = {
    'X-Unity-Version': '2022.3.62f2',
    'User-Agent': UA,
    'Accept-Encoding': 'deflate, gzip',
}

#获取最新版本的HousamoAPI更新User-Agent
res0 = requests.get(base_url + '/api/status/version', headers=HEADER_GET)
UA = 'LiveAHeroAPI/' + res0.json().get("client") + ' Android OS 12 / API-32 (V417IR/1747) Redmi 2201116SC'
with open("UA.txt", "w") as f:
    f.write(f"{UA}\n")
    f.write(f"{random.random()}\n")    #防止官方长期不更新API仓库不活跃

#登录
def login_by_authkey(userKey):
    with requests.Session() as s:
        s.headers.update(HEADER_GET)
        s.headers.update({
            "user-identifier": userKey,
        })
        
        login = s.get(f"{base_url}/api/user/login")
        login.raise_for_status()
        print("login status:", login.status_code)
    
        sync_items = s.get(f"{base_url}/api/user/sync/items")
        sync_items.raise_for_status()
        print("sync items status:", sync_items.status_code)
    
        login_popup = s.get(f"{base_url}/api/user/login/popup/get")
        login_popup.raise_for_status()
        print("login popup status:", login_popup.status_code)

if __name__ == '__main__':
    for name, userKey in os.environ.items():
        if name.startswith('USERKEY_') and userKey:
            login_by_authkey(userKey)
