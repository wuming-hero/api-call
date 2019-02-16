# -*-coding:utf-8-*-
import json

import requests


class Union(object):
    # union common headers
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 8.0.0; FRD-AL00 Build/HUAWEIFRD-AL00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/68.0.3440.91 Mobile Safari/537.36; unicom{version:android@6.002,desmobile:13123936686};devicetype{deviceBrand:HUAWEI,deviceModel:FRD-AL00}'
    }
    # 签到地址
    check_in_url = 'https://act.10010.com/SigninApp/signin/daySign.do'
    param = {'className': 'signinIndex'}

    '''
    传入cookie字符传进行签到
    '''

    def checkin(self, cookie_str):
        cookie_array = cookie_str.split(";")
        cookies = {}
        for item in cookie_array:
            obj = item.split("=")
            cookies[str.lstrip(obj[0])] = obj[1]
        res = requests.post(self.check_in_url, self.param, cookies=cookies, headers=self.headers)
        print 'ret', res.content
        ret_json = json.loads(res.content)
        msg_code = ret_json['msgCode']
        if msg_code == '0000':
            return {'success': True, 'coin': ret_json['prizeCount'], 'times': ret_json['continuCount']}
        return {'success': False, 'error': msg_code + ':' + ret_json['message']}


wuming_cookie_obj = {
    'wuming': 'UID=lp8fheFTt02wDuNWBfhPH78Ay6Y2bLsr; Hm_lvt_9208c8c641bfb0560ce7884c36938d9d=1546832796; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22%24device_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E5%BC%95%E8%8D%90%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcellphonefront.unicompayment.com%3A55363%2Fjdstore%2Forder%2Fdirector%2Fdirector.do%22%2C%22%24latest_referrer_host%22%3A%22cellphonefront.unicompayment.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; mallcity=36|360; WT_FPC=id=2709fc09eebae98cde91530979760339:lv=1550164786664:ss=1550163657671; route5=2ce6a9ddc711bf05dcdaab530afb52af; city=036|360; MUT_S=android8.0.0; login_type=01; ecs_acc=dRQj2rWvVFADe38Hql+ubtqw40HmEW0yMW679UA2c5YWz0pKkZ5W7uMVZjLClAHdZiZt1hty6qBuhad7mrT3jQZ5yOhzsORbH4rBYtHzEsJFchbgZp5AK9DIXlGm+vxb6YMp0b+GgFZ9T996HE4sQKXb44GRZbKC1fAJZHmJA3g=; cw_mutual=6ff66a046d4cb9a67af6f2af5f74c32174fc1e297e76168e140c26396069181b57620e03b74461549517547139ee82ed04dfb10548e02ddbd8c08146c201ec08; ecs_token=eyJkYXRhIjoiNWVjMzc1MzNjZDhiYmJhZTEwYWQ1NDMzYjIyNDJkODc1YThhMjBiZmJjYWIwZDNhOTI4NTNkYTcwODBmZGRlYmIyZmNjM2FlNDZiOWEwZjNiMTg0NjhhY2Q3OTAzMDU1NWNiNTlkM2RkNjEyZjJiN2ZkZTJkMGMwYmViZWM5MWNlM2NjMTBmYmMxOWUyOGM1OTlhMDkxNzkwODIwMDAzNTZlZjNjMDEyNjg4Y2IxOWY4NDViOWZmZmY2MjMyNWU3IiwidmVyc2lvbiI6IjAwIn0=; jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJtb2JpbGUiOiIxMzEyMzkzNjY4NiIsInBybyI6IjAzNiIsImNpdHkiOiIzNjAiLCJpZCI6IjA0NjQzNmNmYTZjZDJlMDJiNjI4YWNmODAzODM4NjkwIn0.zXjmCiIr3xL_PfiIBq7GhXirrx8lRdNwj5NbywLioUk; clientid=36|360; JSESSIONID=3pWVcntCS9HMhNJ0ps2znQnTbXpHVpty0ncFsj1NBh6bwd2FP7jy!-1453709422',
}
wuming2_cookie_obj = {
    'wuming2': 'UID=lp8fheFTt02wDuNWBfhPH78Ay6Y2bLsr; Hm_lvt_9208c8c641bfb0560ce7884c36938d9d=1546832796; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22%24device_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E5%BC%95%E8%8D%90%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcellphonefront.unicompayment.com%3A55363%2Fjdstore%2Forder%2Fdirector%2Fdirector.do%22%2C%22%24latest_referrer_host%22%3A%22cellphonefront.unicompayment.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; mallcity=36|360; WT_FPC=id=2709fc09eebae98cde91530979760339:lv=1550164786664:ss=1550163657671; route5=2ce6a9ddc711bf05dcdaab530afb52af; city=036|360; MUT_S=android8.0.0; login_type=01; ecs_acc=szyb2lXmR43XMuJpk83tK/m6oBpIUfl++o3bfx0c7vsK1XEGwpWM2nDrFrHErzLhdPq3a+0ndj3hzWcDGaTRjN0XvSshbPCoHf5HWfBgXt8iVPzhZDrfzN3LloLBIzr50P3T+uzPsArn169t73H+VswRm5tYp8tmMTblZf03uQw=; cw_mutual=6ff66a046d4cb9a67af6f2af5f74c32174fc1e297e76168e140c26396069181b1b5883df43a6d08d94f70695d181883e779602c412fec6c4918d1151bb1bad4d; ecs_token=eyJkYXRhIjoiNWVjMzc1MzNjZDhiYmJhZTEwYWQ1NDMzYjIyNDJkODc1YThhMjBiZmJjYWIwZDNhOTI4NTNkYTcwODBmZGRlYjg5MGFkZjdlY2Q5NjNmYTUwY2U0NzY3Yzk1NzNlYjY0NTE4NjFiNGFkNWJkMDliZGZiMTk4MGIxNGYyNjljZmMyODFlYjEyOGJkNjdjZDY1YjRlMmI4OGU3NTc3ZjBjNmU0ODc0ODVjNDZkMjg0ZDc4MTM0N2YzOGFhZjdiNzg4IiwidmVyc2lvbiI6IjAwIn0=; jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJtb2JpbGUiOiIxMzI4MjE4NjU4NiIsInBybyI6IjAzNiIsImNpdHkiOiIzNjAiLCJpZCI6IjFiM2NkZjJjMDk1M2M0ZjFlYjc5NWY2NjI4MWZhM2Y4In0.zQ9IySXqYcAa72AmnrTLu3bT3ae686lYg5fH3JDTiOI; clientid=36|360; JSESSIONID=9gBvcnzJ3Wt75FysHDw25ht6HDjlh4pvgCsj7lpR2h0tWlPfkJgh!-1453709422'
}
ying_cookie_obj = {
    'ying': 'UID=lp8fheFTt02wDuNWBfhPH78Ay6Y2bLsr; Hm_lvt_9208c8c641bfb0560ce7884c36938d9d=1546832796; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22%24device_id%22%3A%221687e023b04169-0b64076bfc3c6c-4d72287c-230400-1687e023b0559%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E5%BC%95%E8%8D%90%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcellphonefront.unicompayment.com%3A55363%2Fjdstore%2Forder%2Fdirector%2Fdirector.do%22%2C%22%24latest_referrer_host%22%3A%22cellphonefront.unicompayment.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; mallcity=36|360; WT_FPC=id=2709fc09eebae98cde91530979760339:lv=1550164786664:ss=1550163657671; route5=2ce6a9ddc711bf05dcdaab530afb52af; city=036|360; MUT_S=android8.0.0; login_type=06; ecs_acc=jA7f4pizXCEWAKaiUc75MJqE9DW+L3ljtIofKKUrQoZgrnQuZ9B0CMSmFoV0bvBgTzRAjzSFaqHkdnXUizApQD9QRHBKQ00DX6UXux7XcfWphRVpOZtS8cYpRu2wYl44NiIgbXeybDSagxz31pdd8GVKKvnpXgBOnbKA7cCL53s=; cw_mutual=6ff66a046d4cb9a67af6f2af5f74c32174fc1e297e76168e140c26396069181b6c9fea676bb32e8ef30c8f5fdab7c8341348a7a3f885cba36b913ba2686b1a43; ecs_token=eyJkYXRhIjoiNWVjMzc1MzNjZDhiYmJhZTEwYWQ1NDMzYjIyNDJkODc2M2Q4ZWU2M2U4ZjAxYTk5OGEzNTQ2NDcwMDFmNzI3NDk5ODM0MWM1ODY5ZjVhZjVlZDM2MTYxNzE1ZTMzYzc3NjhmZTAyMGNlMjEzNTlmM2MyOTNmODdkZDIyYmMyN2JiMmVhOWJmNjE2Mjk3OGYxYmUxYjE4NGYyN2QyNDdjYzVmMDExM2E5OGZhNGFkNDY0OWI0ZTBiOWQwZDkyZDJkIiwidmVyc2lvbiI6IjAwIn0=; jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJtb2JpbGUiOiIxNTY1ODgzNzc5MiIsInBybyI6IjAzNiIsImNpdHkiOiIzNjAiLCJpZCI6IjI1ZmQzNTFmMTc5ZjM5MjA4YTQwYmIwZWRlMDY0MWE3In0.3wYqdJm-S6Cw0MPl7OrcbAgWXRFo6QpjAXlI13n8oSk; clientid=36|360; JSESSIONID=GVpCcnzHdBhThtsvT8QBGLHPLH5p0zpPjFHW3vST1mPHLQrb1pH2!-1453709422'
}

cookie_list = [wuming_cookie_obj, wuming2_cookie_obj, ying_cookie_obj]
union = Union()
# 遍历 cookie 进行业务操作
for cookie_obj in cookie_list:
    for name, cookie_str in cookie_obj.items():
        # 签到
        ret = union.checkin(cookie_str)
        if ret['success']:
            print u'%s 签到成功, 奖励: %s 金币，连续次数：%s' % (name, ret['coin'], ret['times'])
        else:
            print u'%s 签到失败，原因：%s' % (name, ret['error'])

        # TODO 日常抽奖

        # TODO 日常中国微博得积分
