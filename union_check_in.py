# -*-coding:utf-8-*-
import requests

cookie_str = 'UID=lp8fheFTt02wDuNWBfhPH78Ay6Y2bLsr; Hm_lvt_9208c8c641bfb0560ce7884c36938d9d=1546832796; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22%24device_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E5%BC%95%E8%8D%90%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcellphonefront.unicompayment.com%3A55363%2Fjdstore%2Forder%2Fdirector%2Fdirector.do%22%2C%22%24latest_referrer_host%22%3A%22cellphonefront.unicompayment.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; mallcity=36|360; gipgeo=36|360; clientid=36|360; WT_FPC=id=2709fc09eebae98cde91530979760339:lv=1550050992790:ss=1550050968328; city=036|360; MUT_S=android8.0.0; login_type=01; cw_mutual=6ff66a046d4cb9a67af6f2af5f74c32174fc1e297e76168e140c26396069181b57620e03b74461549517547139ee82ed04dfb10548e02ddbd8c08146c201ec08; ecs_acc=evvg7+dG+3FedDe8O2a9O39EeTKJUYFhGnAHsnIDOmPgjJd/ZHqHkXlspLigMP63z1rw2ZbwKXgryRSRlzvur7yV3Hp55xx0+xKit1R2VjXOme4Ac8CKvq5FLu/nTOUR0Z5xH4CvNP+ZujMX4UluvnvNNlaMdBtVVmHRd5jd+k4=; ecs_token=eyJkYXRhIjoiNWVjMzc1MzNjZDhiYmJhZTEwYWQ1NDMzYjIyNDJkODc1YThhMjBiZmJjYWIwZDNhOTI4NTNkYTcwODBmZGRlYmJiNTc0M2IxNmRhMjViY2Y4ODBhYjIwMDg5ZWFmOTg3YTk3MWJlMGRjNzQ3NzMxZTYzOGY4NGJkMGUwZjJkNTI0YjAwZmI4ZWNjZjM0ZmVkNTRiOTcyMjZlMzgyMGI2YTA4YjRiYWYyOGZiZjQ5NzEwYjdkNGRlOWRjYmE2NGVhIiwidmVyc2lvbiI6IjAwIn0=; jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJtb2JpbGUiOiIxMzEyMzkzNjY4NiIsInBybyI6IjAzNiIsImNpdHkiOiIzNjAiLCJpZCI6IjE5ZWQ2MmFhOWEzZWE3NjU2MDE5Njc4NmRhMDhiMDkzIn0.PQfkJf3gFMnbNLLQTNgJ1GXPWq4zXMtiFRmlmuw9xdw; route5=0d61361d213b970982b03a659ea1c842; JSESSIONID=QfP4ckNZQQFn7WWgWHBpHQS95hLnYc3LNWLsplfQCz2ppxt2JKGk!1805794593'
cookie_array = cookie_str.split(";")
cookies = {}
for item in cookie_array:
    obj = item.split("=")
    cookies[str.lstrip(obj[0])] = obj[1]

# print 'cookies: ', cookies

# 无需headers 也能成功请求，加上更逼真
headers = {
    'User-Agent': 'Mozilla/5.0 (Linux; Android 8.0.0; FRD-AL00 Build/HUAWEIFRD-AL00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/68.0.3440.91 Mobile Safari/537.36; unicom{version:android@6.002,desmobile:13123936686};devicetype{deviceBrand:HUAWEI,deviceModel:FRD-AL00}'
}

# 签到
url = 'https://act.10010.com/SigninApp/signin/daySign.do'
user_agent = 'Mozilla/5.0 (Linux; Android 8.0.0; FRD-AL00 Build/HUAWEIFRD-AL00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/66.0.3359.126 Mobile Safari/537.36; unicom{version:android@5.93,desmobile:13123936686};devicetype{deviceBrand:HUAWEI,deviceModel:FRD-AL00}'
param = {
    'className': 'signinIndex'
}
res = requests.post(url, param, cookies=cookies, headers=headers)
print '------------'
print res, res.text


