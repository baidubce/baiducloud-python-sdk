import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cfc.api.cfc_client import CfcClient
from baiducloud_python_sdk_cfc import models as cfc_models


class CfcClientTest(unittest.TestCase):
    """CfcClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = CfcClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_create_alias(self):
        self.client.create_alias(cfc_models.CreateAliasRequest())

    def test_create_event_source_mapping(self):
        self.client.create_event_source_mapping(cfc_models.CreateEventSourceMappingRequest())

    def test_create_flow(self):
        self.client.create_flow(cfc_models.CreateFlowRequest())

    def test_create_function(self):
        self.client.create_function(cfc_models.CreateFunctionRequest())

    def test_create_trigger(self):
        self.client.create_trigger(cfc_models.CreateTriggerRequest())

    def test_delete_alias(self):
        self.client.delete_alias(cfc_models.DeleteAliasRequest())

    def test_delete_event_source_mapping(self):
        self.client.delete_event_source_mapping(cfc_models.DeleteEventSourceMappingRequest())

    def test_delete_function(self):
        self.client.delete_function(cfc_models.DeleteFunctionRequest())

    def test_delete_reserved_concurrency(self):
        self.client.delete_reserved_concurrency(cfc_models.DeleteReservedConcurrencyRequest())

    def test_delete_trigger(self):
        self.client.delete_trigger(cfc_models.DeleteTriggerRequest())

    def test_delete_workflow(self):
        self.client.delete_workflow(cfc_models.DeleteWorkflowRequest())

    def test_describe_execution(self):
        self.client.describe_execution(cfc_models.DescribeExecutionRequest())

    def test_describe_flow(self):
        self.client.describe_flow(cfc_models.DescribeFlowRequest())

    def test_get_alias(self):
        self.client.get_alias(cfc_models.GetAliasRequest())

    def test_get_event_source_mapping(self):
        self.client.get_event_source_mapping(cfc_models.GetEventSourceMappingRequest())

    def test_get_execution_history(self):
        self.client.get_execution_history(cfc_models.GetExecutionHistoryRequest())

    def test_get_function(self):
        self.client.get_function(cfc_models.GetFunctionRequest())

    def test_get_function_configuration(self):
        self.client.get_function_configuration(cfc_models.GetFunctionConfigurationRequest())

    def test_invocations(self):
        self.client.invocations(cfc_models.InvocationsRequest())

    def test_list_aliases(self):
        self.client.list_aliases(cfc_models.ListAliasesRequest())

    def test_list_event_source_mappings(self):
        self.client.list_event_source_mappings(cfc_models.ListEventSourceMappingsRequest())

    def test_list_executions(self):
        self.client.list_executions(cfc_models.ListExecutionsRequest())

    def test_list_flow(self):
        self.client.list_flow()

    def test_list_functions(self):
        self.client.list_functions(cfc_models.ListFunctionsRequest())

    def test_list_triggers(self):
        self.client.list_triggers(cfc_models.ListTriggersRequest())

    def test_list_versions_by_function(self):
        self.client.list_versions_by_function(cfc_models.ListVersionsByFunctionRequest())

    def test_publish_version(self):
        self.client.publish_version(cfc_models.PublishVersionRequest())

    def test_set_reserved_concurrency(self):
        self.client.set_reserved_concurrency(cfc_models.SetReservedConcurrencyRequest())

    def test_start_execution(self):
        self.client.start_execution(cfc_models.StartExecutionRequest())

    def test_stop_execution(self):
        self.client.stop_execution(cfc_models.StopExecutionRequest())

    def test_update_alias(self):
        self.client.update_alias(cfc_models.UpdateAliasRequest())

    def test_update_event_source_mapping(self):
        self.client.update_event_source_mapping(cfc_models.UpdateEventSourceMappingRequest())

    def test_update_flow(self):
        self.client.update_flow(cfc_models.UpdateFlowRequest())

    def test_update_function_code(self):
        self.client.update_function_code(cfc_models.UpdateFunctionCodeRequest())

    def test_update_function_config(self):
        self.client.update_function_config(cfc_models.UpdateFunctionConfigRequest())

    def test_update_trigger(self):
        self.client.update_trigger(cfc_models.UpdateTriggerRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(CfcClientTest("test_create_alias"))
    suite.addTest(CfcClientTest("test_create_event_source_mapping"))
    suite.addTest(CfcClientTest("test_create_flow"))
    suite.addTest(CfcClientTest("test_create_function"))
    suite.addTest(CfcClientTest("test_create_trigger"))
    suite.addTest(CfcClientTest("test_delete_alias"))
    suite.addTest(CfcClientTest("test_delete_event_source_mapping"))
    suite.addTest(CfcClientTest("test_delete_function"))
    suite.addTest(CfcClientTest("test_delete_reserved_concurrency"))
    suite.addTest(CfcClientTest("test_delete_trigger"))
    suite.addTest(CfcClientTest("test_delete_workflow"))
    suite.addTest(CfcClientTest("test_describe_execution"))
    suite.addTest(CfcClientTest("test_describe_flow"))
    suite.addTest(CfcClientTest("test_get_alias"))
    suite.addTest(CfcClientTest("test_get_event_source_mapping"))
    suite.addTest(CfcClientTest("test_get_execution_history"))
    suite.addTest(CfcClientTest("test_get_function"))
    suite.addTest(CfcClientTest("test_get_function_configuration"))
    suite.addTest(CfcClientTest("test_invocations"))
    suite.addTest(CfcClientTest("test_list_aliases"))
    suite.addTest(CfcClientTest("test_list_event_source_mappings"))
    suite.addTest(CfcClientTest("test_list_executions"))
    suite.addTest(CfcClientTest("test_list_flow"))
    suite.addTest(CfcClientTest("test_list_functions"))
    suite.addTest(CfcClientTest("test_list_triggers"))
    suite.addTest(CfcClientTest("test_list_versions_by_function"))
    suite.addTest(CfcClientTest("test_publish_version"))
    suite.addTest(CfcClientTest("test_set_reserved_concurrency"))
    suite.addTest(CfcClientTest("test_start_execution"))
    suite.addTest(CfcClientTest("test_stop_execution"))
    suite.addTest(CfcClientTest("test_update_alias"))
    suite.addTest(CfcClientTest("test_update_event_source_mapping"))
    suite.addTest(CfcClientTest("test_update_flow"))
    suite.addTest(CfcClientTest("test_update_function_code"))
    suite.addTest(CfcClientTest("test_update_function_config"))
    suite.addTest(CfcClientTest("test_update_trigger"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
