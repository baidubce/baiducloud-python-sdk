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

    def test_expand_broker_disk_capacity(self):
        self.client.expand_broker_disk_capacity(rabbitmq_models.ExpandBrokerDiskCapacityRequest())

    def test_get_action(self):
        self.client.get_action(rabbitmq_models.GetActionRequest())

    def test_get_cluster_access_endpoints(self):
        self.client.get_cluster_access_endpoints(rabbitmq_models.GetClusterAccessEndpointsRequest())

    def test_get_cluster_detail(self):
        self.client.get_cluster_detail(rabbitmq_models.GetClusterDetailRequest())

    def test_get_cluster_nodes(self):
        self.client.get_cluster_nodes(rabbitmq_models.GetClusterNodesRequest())

    def test_get_operation(self):
        self.client.get_operation(rabbitmq_models.GetOperationRequest())

    def test_increase_broker_count(self):
        self.client.increase_broker_count(rabbitmq_models.IncreaseBrokerCountRequest())

    def test_list_actions(self):
        self.client.list_actions(rabbitmq_models.ListActionsRequest())

    def test_list_clusters(self):
        self.client.list_clusters(rabbitmq_models.ListClustersRequest())

    def test_start_cluster(self):
        self.client.start_cluster(rabbitmq_models.StartClusterRequest())

    def test_stop_cluster(self):
        self.client.stop_cluster(rabbitmq_models.StopClusterRequest())

    def test_switch_cluster_public_access(self):
        self.client.switch_cluster_public_access(rabbitmq_models.SwitchClusterPublicAccessRequest())

    def test_update_broker_node_type(self):
        self.client.update_broker_node_type(rabbitmq_models.UpdateBrokerNodeTypeRequest())

    def test_update_security_groups(self):
        self.client.update_security_groups(rabbitmq_models.UpdateSecurityGroupsRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(RabbitmqClientTest("test_create_cluster"))
    suite.addTest(RabbitmqClientTest("test_delete_cluster"))
    suite.addTest(RabbitmqClientTest("test_expand_broker_disk_capacity"))
    suite.addTest(RabbitmqClientTest("test_get_action"))
    suite.addTest(RabbitmqClientTest("test_get_cluster_access_endpoints"))
    suite.addTest(RabbitmqClientTest("test_get_cluster_detail"))
    suite.addTest(RabbitmqClientTest("test_get_cluster_nodes"))
    suite.addTest(RabbitmqClientTest("test_get_operation"))
    suite.addTest(RabbitmqClientTest("test_increase_broker_count"))
    suite.addTest(RabbitmqClientTest("test_list_actions"))
    suite.addTest(RabbitmqClientTest("test_list_clusters"))
    suite.addTest(RabbitmqClientTest("test_start_cluster"))
    suite.addTest(RabbitmqClientTest("test_stop_cluster"))
    suite.addTest(RabbitmqClientTest("test_switch_cluster_public_access"))
    suite.addTest(RabbitmqClientTest("test_update_broker_node_type"))
    suite.addTest(RabbitmqClientTest("test_update_security_groups"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
