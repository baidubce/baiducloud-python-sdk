import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.auth.api_key_credentials import ApiKeyCredentials
from baiducloud_python_sdk_core.auth.access_token_credentials import AccessTokenCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_agentworks.api.agentworks_client import AgentworksClient
from baiducloud_python_sdk_agentworks import models as agentworks_models


class AgentworksClientTest(unittest.TestCase):
    """AgentworksClient unit test stubs"""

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

        self.client = AgentworksClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_cancel_turn(self):
        self.client.cancel_turn(agentworks_models.CancelTurnRequest())

    def test_check_model_connectivity(self):
        self.client.check_model_connectivity(agentworks_models.CheckModelConnectivityRequest())

    def test_create_agent(self):
        self.client.create_agent(agentworks_models.CreateAgentRequest())

    def test_create_mcp(self):
        self.client.create_mcp(agentworks_models.CreateMcpRequest())

    def test_create_model_service(self):
        self.client.create_model_service(agentworks_models.CreateModelServiceRequest())

    def test_create_session(self):
        self.client.create_session(agentworks_models.CreateSessionRequest())

    def test_delete_agent(self):
        self.client.delete_agent(agentworks_models.DeleteAgentRequest())

    def test_delete_conversation(self):
        self.client.delete_conversation(agentworks_models.DeleteConversationRequest())

    def test_delete_file(self):
        self.client.delete_file(agentworks_models.DeleteFileRequest())

    def test_delete_mcp(self):
        self.client.delete_mcp(agentworks_models.DeleteMcpRequest())

    def test_delete_model_service(self):
        self.client.delete_model_service(agentworks_models.DeleteModelServiceRequest())

    def test_download_file(self):
        self.client.download_file(agentworks_models.DownloadFileRequest())

    def test_query_a_single_chat_record(self):
        self.client.query_a_single_chat_record(agentworks_models.QueryASingleChatRecordRequest())

    def test_query_a_single_session(self):
        self.client.query_a_single_session(agentworks_models.QueryASingleSessionRequest())

    def test_query_agent_details(self):
        self.client.query_agent_details(agentworks_models.QueryAgentDetailsRequest())

    def test_query_agent_list(self):
        self.client.query_agent_list(agentworks_models.QueryAgentListRequest())

    def test_query_chat_history_list(self):
        self.client.query_chat_history_list(agentworks_models.QueryChatHistoryListRequest())

    def test_query_file_list(self):
        self.client.query_file_list(agentworks_models.QueryFileListRequest())

    def test_query_mcp_details(self):
        self.client.query_mcp_details(agentworks_models.QueryMcpDetailsRequest())

    def test_query_mcp_list(self):
        self.client.query_mcp_list(agentworks_models.QueryMcpListRequest())

    def test_query_mcp_tool_list(self):
        self.client.query_mcp_tool_list(agentworks_models.QueryMcpToolListRequest())

    def test_query_model_list(self):
        self.client.query_model_list(agentworks_models.QueryModelListRequest())

    def test_query_session_list(self):
        self.client.query_session_list(agentworks_models.QuerySessionListRequest())

    def test_subscribe_session_events(self):
        self.client.subscribe_session_events(agentworks_models.SubscribeSessionEventsRequest())

    def test_synchronize_message_sending(self):
        self.client.synchronize_message_sending(agentworks_models.SynchronizeMessageSendingRequest())

    def test_update_agent(self):
        self.client.update_agent(agentworks_models.UpdateAgentRequest())

    def test_update_mcp(self):
        self.client.update_mcp(agentworks_models.UpdateMcpRequest())

    def test_update_model_service(self):
        self.client.update_model_service(agentworks_models.UpdateModelServiceRequest())

    def test_upload_file(self):
        self.client.upload_file(agentworks_models.UploadFileRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(AgentworksClientTest("test_cancel_turn"))
    suite.addTest(AgentworksClientTest("test_check_model_connectivity"))
    suite.addTest(AgentworksClientTest("test_create_agent"))
    suite.addTest(AgentworksClientTest("test_create_mcp"))
    suite.addTest(AgentworksClientTest("test_create_model_service"))
    suite.addTest(AgentworksClientTest("test_create_session"))
    suite.addTest(AgentworksClientTest("test_delete_agent"))
    suite.addTest(AgentworksClientTest("test_delete_conversation"))
    suite.addTest(AgentworksClientTest("test_delete_file"))
    suite.addTest(AgentworksClientTest("test_delete_mcp"))
    suite.addTest(AgentworksClientTest("test_delete_model_service"))
    suite.addTest(AgentworksClientTest("test_download_file"))
    suite.addTest(AgentworksClientTest("test_query_a_single_chat_record"))
    suite.addTest(AgentworksClientTest("test_query_a_single_session"))
    suite.addTest(AgentworksClientTest("test_query_agent_details"))
    suite.addTest(AgentworksClientTest("test_query_agent_list"))
    suite.addTest(AgentworksClientTest("test_query_chat_history_list"))
    suite.addTest(AgentworksClientTest("test_query_file_list"))
    suite.addTest(AgentworksClientTest("test_query_mcp_details"))
    suite.addTest(AgentworksClientTest("test_query_mcp_list"))
    suite.addTest(AgentworksClientTest("test_query_mcp_tool_list"))
    suite.addTest(AgentworksClientTest("test_query_model_list"))
    suite.addTest(AgentworksClientTest("test_query_session_list"))
    suite.addTest(AgentworksClientTest("test_subscribe_session_events"))
    suite.addTest(AgentworksClientTest("test_synchronize_message_sending"))
    suite.addTest(AgentworksClientTest("test_update_agent"))
    suite.addTest(AgentworksClientTest("test_update_mcp"))
    suite.addTest(AgentworksClientTest("test_update_model_service"))
    suite.addTest(AgentworksClientTest("test_upload_file"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
