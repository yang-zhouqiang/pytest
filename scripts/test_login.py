import pytest
import requests
class TestLogin:
    url = "https://v2.xxapi.cn/api/ip"
    ip_list = [
        {
            "ip":"192.168.199.180"
        },
        {
            "ip":"192.168.199.188"
        }
    ]
    # 测试登录的方法
    @pytest.mark.parametrize("ip2",ip_list)
    def test_login(self,ip2):
        #获取ip
        data = ip2.get("ip")
        #请求参数
        response = requests.post(self.url,data=data)
        #获取响应数据
        response_dict = response.json()
        address = response_dict.get("data").get("address")
        assert address == "中国上海市普陀区"