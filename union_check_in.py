# -*-coding:utf-8-*-
import requests

cookie_str = 'city=036|360; MUT_S=android7.0; route=756a163e3e20b9403125250dac362c65; MUT_V=android%405.93; SHOP_PROV_CITY=; cw_mutual=6ff66a046d4cb9a67af6f2af5f74c321d4a028fd6f074ff454da06ce7c95404076d05979fb74984376741ba2ad73d5b462ece39bb54fc7af8f0dfe39ce9dc3fd; clientid=36|360; _uop_id=npfauth_tipjm11d133fc8e34e84d8a4897479d4e167b07d65l7juj5; CaptchaCode=I4rYT7PKzdMDF6oN8quV52LAUpZg5pYNM96ZWhtN1hU=; WT_FPC=id=2709fc09eebae98cde91530979760339:lv=1539012660429:ss=1539012660396; ecs_acc=v1092P26m6uxTjmtiXyIptfLcD9VH8AXGbWqMv4mtr/QgShZH8stGJoR6UBdb+irQGOAl00/XukzeeZ1sOcCoTJSJTx6WNd0wieC8Cp+KrjEuV2nJCvrgt8MnZa+HVdLBKWiDwrN0ThvdckGvB9X1E6b2sg6lJflawUG0Gz89Wk=; ecs_token=eyJkYXRhIjoiMTMyYzJlNGFmOTFiOWU0ZTRmMmMyMDQwOWVkNWU5NDJlODE5M2NkZWM5NzExNjcxOTkzNDgxZjM4NzhjM2YxZjY2NGIyMmM2NGZkZjVmOTJjYWU4YjZmYzMyN2IxOWQ3ZTY3N2ZlNTZmMjJlMWFhN2U4N2VjYzIzZTcyMzAzNTlmNjQ5ODY0Mzk3MGRhZDcyNGQ1ZWI1MWZiMGZiZmFmMCIsInZlcnNpb24iOiIwMCJ9; route5=5e7551344c68fe13e1b247f15e22e28f; JSESSIONID=CvGnbT2SKKKHy6JtX1qSMyqnLGW12qS1L5NBN1wsDphDYXZlHvns!-1165342919'
cookies = {
    'city': '036|360',
    'MUT_S': 'android7.0',
    'route': '756a163e3e20b9403125250dac362c65',
    'MUT_V': 'android%405.93',
    'SHOP_PROV_CITY': '',
    'cw_mutual': '6ff66a046d4cb9a67af6f2af5f74c321d4a028fd6f074ff454da06ce7c95404076d05979fb74984376741ba2ad73d5b462ece39bb54fc7af8f0dfe39ce9dc3fd; ',
    'clientid': '36|360',
    ' _uop_id': 'npfauth_tipjm11d133fc8e34e84d8a4897479d4e167b07d65l7juj5',
    'CaptchaCode': 'I4rYT7PKzdMDF6oN8quV52LAUpZg5pYNM96ZWhtN1hU=',
    'WT_FPC': '',
    'id': '2709fc09eebae98cde91530979760339:lv=1539012660429:ss=1539012660396; ',
    'ecs_acc': 'v1092P26m6uxTjmtiXyIptfLcD9VH8AXGbWqMv4mtr/QgShZH8stGJoR6UBdb+irQGOAl00/XukzeeZ1sOcCoTJSJTx6WNd0wieC8Cp+KrjEuV2nJCvrgt8MnZa+HVdLBKWiDwrN0ThvdckGvB9X1E6b2sg6lJflawUG0Gz89Wk=; ',
    'ecs_token': 'eyJkYXRhIjoiMTMyYzJlNGFmOTFiOWU0ZTRmMmMyMDQwOWVkNWU5NDJlODE5M2NkZWM5NzExNjcxOTkzNDgxZjM4NzhjM2YxZjY2NGIyMmM2NGZkZjVmOTJjYWU4YjZmYzMyN2IxOWQ3ZTY3N2ZlNTZmMjJlMWFhN2U4N2VjYzIzZTcyMzAzNTlmNjQ5ODY0Mzk3MGRhZDcyNGQ1ZWI1MWZiMGZiZmFmMCIsInZlcnNpb24iOiIwMCJ9; ',
    'route5': '5e7551344c68fe13e1b247f15e22e28f; ',
    'JSESSIONID': 'CvGnbT2SKKKHy6JtX1qSMyqnLGW12qS1L5NBN1wsDphDYXZlHvns!-1165342919'
}

url = 'https://act.10010.com/SigninApp/signin/daySign.do'
user_agent = 'Mozilla/5.0 (Linux; Android 8.0.0; FRD-AL00 Build/HUAWEIFRD-AL00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/66.0.3359.126 Mobile Safari/537.36; unicom{version:android@5.93,desmobile:13123936686};devicetype{deviceBrand:HUAWEI,deviceModel:FRD-AL00}'
param = {
    'className': 'signinIndex'
}
res = requests.post(url, param, cookies=cookies)
print '------------'
print res
