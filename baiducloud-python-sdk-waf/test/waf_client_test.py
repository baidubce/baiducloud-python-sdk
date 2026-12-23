import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_waf.api.waf_client import WafClient
from baiducloud_python_sdk_waf import models as waf_models


class WafClientTest(unittest.TestCase):
    """WafClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = WafClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_instance_list(self):
        self.client.instance_list(waf_models.InstanceListRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(WafClientTest("test_instance_list"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
