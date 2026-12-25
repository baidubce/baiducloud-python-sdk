import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cloudflow.api.cloudflow_client import CloudflowClient
from baiducloud_python_sdk_cloudflow import models as cloudflow_models


class CloudflowClientTest(unittest.TestCase):
    """CloudflowClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = CloudflowClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_create_migration_from_list(self):
        self.client.create_migration_from_list(cloudflow_models.CreateMigrationFromListRequest())

    def test_create_migration_task(self):
        self.client.create_migration_task(cloudflow_models.CreateMigrationTaskRequest())

    def test_delete_migration_task(self):
        self.client.delete_migration_task(cloudflow_models.DeleteMigrationTaskRequest())

    def test_get_migration_result(self):
        self.client.get_migration_result(cloudflow_models.GetMigrationResultRequest())

    def test_get_migration_task(self):
        self.client.get_migration_task(cloudflow_models.GetMigrationTaskRequest())

    def test_list_agents(self):
        self.client.list_agents()

    def test_list_migration_tasks_simple(self):
        self.client.list_migration_tasks_simple()

    def test_pause_migration_task(self):
        self.client.pause_migration_task(cloudflow_models.PauseMigrationTaskRequest())

    def test_resume_migration_task(self):
        self.client.resume_migration_task(cloudflow_models.ResumeMigrationTaskRequest())

    def test_retry_migration_task(self):
        self.client.retry_migration_task(cloudflow_models.RetryMigrationTaskRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(CloudflowClientTest("test_create_migration_from_list"))
    suite.addTest(CloudflowClientTest("test_create_migration_task"))
    suite.addTest(CloudflowClientTest("test_delete_migration_task"))
    suite.addTest(CloudflowClientTest("test_get_migration_result"))
    suite.addTest(CloudflowClientTest("test_get_migration_task"))
    suite.addTest(CloudflowClientTest("test_list_agents"))
    suite.addTest(CloudflowClientTest("test_list_migration_tasks_simple"))
    suite.addTest(CloudflowClientTest("test_pause_migration_task"))
    suite.addTest(CloudflowClientTest("test_resume_migration_task"))
    suite.addTest(CloudflowClientTest("test_retry_migration_task"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
