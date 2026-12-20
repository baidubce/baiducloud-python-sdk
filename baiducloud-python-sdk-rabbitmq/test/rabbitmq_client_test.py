import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.auth.api_key_credentials import ApiKeyCredentials
from baiducloud_python_sdk_core.auth.access_token_credentials import AccessTokenCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_rabbitmq.api.rabbitmq_client import RabbitmqClient
from baiducloud_python_sdk_rabbitmq import models as rabbitmq_models


class RabbitmqClientTest(unittest.TestCase):
    """RabbitmqClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''
        API_KEY = ''
        SECRET_KEY = ''

        # ==== AK/SK 鉴权 ====
        # config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        # ==== AccessToken 鉴权（API Key / Secret Key 换取 AccessToken）====
        # config = BceClientConfiguration(credentials=AccessTokenCredentials(API_KEY, SECRET_KEY), endpoint=HOST)

        # ==== API Key 鉴权 ====
        config = BceClientConfiguration(credentials=ApiKeyCredentials(API_KEY), endpoint=HOST)

        self.client = RabbitmqClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_create_cluster(self):
        self.client.create_cluster(rabbitmq_models.CreateClusterRequest())

    def test_delete_cluster(self):
        self.client.delete_cluster(rabbitmq_models.DeleteClusterRequest())

    def test_get_access_endpoints_by_cluster_id(self):
        self.client.get_access_endpoints_by_cluster_id(rabbitmq_models.GetAccessEndpointsByClusterIdRequest())

    def test_get_cluster_detail(self):
        self.client.get_cluster_detail(rabbitmq_models.GetClusterDetailRequest())

    def test_get_nodes_by_cluster(self):
        self.client.get_nodes_by_cluster(rabbitmq_models.GetNodesByClusterRequest())

    def test_get_operations_detail(self):
        self.client.get_operations_detail(rabbitmq_models.GetOperationsDetailRequest())

    def test_query_cluster_list(self):
        self.client.query_cluster_list(rabbitmq_models.QueryClusterListRequest())

    def test_query_task_detail(self):
        self.client.query_task_detail(rabbitmq_models.QueryTaskDetailRequest())

    def test_query_task_list(self):
        self.client.query_task_list(rabbitmq_models.QueryTaskListRequest())

    def test_start_cluster(self):
        self.client.start_cluster(rabbitmq_models.StartClusterRequest())

    def test_stop_cluster(self):
        self.client.stop_cluster(rabbitmq_models.StopClusterRequest())

    def test_switch_eip(self):
        self.client.switch_eip(rabbitmq_models.SwitchEipRequest())

    def test_update_broker_count(self):
        self.client.update_broker_count(rabbitmq_models.UpdateBrokerCountRequest())

    def test_update_broker_node_type(self):
        self.client.update_broker_node_type(rabbitmq_models.UpdateBrokerNodeTypeRequest())

    def test_update_security_groups(self):
        self.client.update_security_groups(rabbitmq_models.UpdateSecurityGroupsRequest())

    def test_updatebroker_disk_capacity(self):
        self.client.updatebroker_disk_capacity(rabbitmq_models.UpdatebrokerDiskCapacityRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(RabbitmqClientTest("test_create_cluster"))
    suite.addTest(RabbitmqClientTest("test_delete_cluster"))
    suite.addTest(RabbitmqClientTest("test_get_access_endpoints_by_cluster_id"))
    suite.addTest(RabbitmqClientTest("test_get_cluster_detail"))
    suite.addTest(RabbitmqClientTest("test_get_nodes_by_cluster"))
    suite.addTest(RabbitmqClientTest("test_get_operations_detail"))
    suite.addTest(RabbitmqClientTest("test_query_cluster_list"))
    suite.addTest(RabbitmqClientTest("test_query_task_detail"))
    suite.addTest(RabbitmqClientTest("test_query_task_list"))
    suite.addTest(RabbitmqClientTest("test_start_cluster"))
    suite.addTest(RabbitmqClientTest("test_stop_cluster"))
    suite.addTest(RabbitmqClientTest("test_switch_eip"))
    suite.addTest(RabbitmqClientTest("test_update_broker_count"))
    suite.addTest(RabbitmqClientTest("test_update_broker_node_type"))
    suite.addTest(RabbitmqClientTest("test_update_security_groups"))
    suite.addTest(RabbitmqClientTest("test_updatebroker_disk_capacity"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
