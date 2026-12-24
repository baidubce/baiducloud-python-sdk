import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_aihc.api.aihc_client import AihcClient
from baiducloud_python_sdk_aihc import models as aihc_models


class AihcClientTest(unittest.TestCase):
    """AihcClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = AihcClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_batch_stop_training_tasks_v2(self):
        self.client.batch_stop_training_tasks_v2(aihc_models.BatchStopTrainingTasksV2Request())

    def test_create_dataset(self):
        self.client.create_dataset(aihc_models.CreateDatasetRequest())

    def test_create_dataset_version(self):
        self.client.create_dataset_version(aihc_models.CreateDatasetVersionRequest())

    def test_create_group_service(self):
        self.client.create_group_service(aihc_models.CreateGroupServiceRequest())

    def test_create_job(self):
        self.client.create_job(aihc_models.CreateJobRequest())

    def test_create_model(self):
        self.client.create_model(aihc_models.CreateModelRequest())

    def test_create_model_version(self):
        self.client.create_model_version(aihc_models.CreateModelVersionRequest())

    def test_create_service(self):
        self.client.create_service(aihc_models.CreateServiceRequest())

    def test_delete_dataset(self):
        self.client.delete_dataset(aihc_models.DeleteDatasetRequest())

    def test_delete_dataset_version(self):
        self.client.delete_dataset_version(aihc_models.DeleteDatasetVersionRequest())

    def test_delete_group_service(self):
        self.client.delete_group_service(aihc_models.DeleteGroupServiceRequest())

    def test_delete_job(self):
        self.client.delete_job(aihc_models.DeleteJobRequest())

    def test_delete_model(self):
        self.client.delete_model(aihc_models.DeleteModelRequest())

    def test_delete_model_version(self):
        self.client.delete_model_version(aihc_models.DeleteModelVersionRequest())

    def test_delete_service(self):
        self.client.delete_service(aihc_models.DeleteServiceRequest())

    def test_delete_service_pod(self):
        self.client.delete_service_pod(aihc_models.DeleteServicePodRequest())

    def test_describe_dataset(self):
        self.client.describe_dataset(aihc_models.DescribeDatasetRequest())

    def test_describe_dataset_version(self):
        self.client.describe_dataset_version(aihc_models.DescribeDatasetVersionRequest())

    def test_describe_dataset_versions(self):
        self.client.describe_dataset_versions(aihc_models.DescribeDatasetVersionsRequest())

    def test_describe_datasets(self):
        self.client.describe_datasets(aihc_models.DescribeDatasetsRequest())

    def test_describe_group_service(self):
        self.client.describe_group_service(aihc_models.DescribeGroupServiceRequest())

    def test_describe_group_service_access(self):
        self.client.describe_group_service_access(aihc_models.DescribeGroupServiceAccessRequest())

    def test_describe_group_services(self):
        self.client.describe_group_services(aihc_models.DescribeGroupServicesRequest())

    def test_describe_job(self):
        self.client.describe_job(aihc_models.DescribeJobRequest())

    def test_describe_job_events(self):
        self.client.describe_job_events(aihc_models.DescribeJobEventsRequest())

    def test_describe_job_logs(self):
        self.client.describe_job_logs(aihc_models.DescribeJobLogsRequest())

    def test_describe_job_metrics(self):
        self.client.describe_job_metrics(aihc_models.DescribeJobMetricsRequest())

    def test_describe_job_nodes(self):
        self.client.describe_job_nodes(aihc_models.DescribeJobNodesRequest())

    def test_describe_job_webterminal(self):
        self.client.describe_job_webterminal(aihc_models.DescribeJobWebterminalRequest())

    def test_describe_jobs(self):
        self.client.describe_jobs(aihc_models.DescribeJobsRequest())

    def test_describe_model(self):
        self.client.describe_model(aihc_models.DescribeModelRequest())

    def test_describe_model_version(self):
        self.client.describe_model_version(aihc_models.DescribeModelVersionRequest())

    def test_describe_model_versions(self):
        self.client.describe_model_versions(aihc_models.DescribeModelVersionsRequest())

    def test_describe_models(self):
        self.client.describe_models(aihc_models.DescribeModelsRequest())

    def test_describe_pod_events(self):
        self.client.describe_pod_events(aihc_models.DescribePodEventsRequest())

    def test_describe_service(self):
        self.client.describe_service(aihc_models.DescribeServiceRequest())

    def test_describe_service_changelog(self):
        self.client.describe_service_changelog(aihc_models.DescribeServiceChangelogRequest())

    def test_describe_service_changelogs(self):
        self.client.describe_service_changelogs(aihc_models.DescribeServiceChangelogsRequest())

    def test_describe_service_logs(self):
        self.client.describe_service_logs(aihc_models.DescribeServiceLogsRequest())

    def test_describe_service_pod_groups(self):
        self.client.describe_service_pod_groups(aihc_models.DescribeServicePodGroupsRequest())

    def test_describe_service_pods(self):
        self.client.describe_service_pods(aihc_models.DescribeServicePodsRequest())

    def test_describe_service_status(self):
        self.client.describe_service_status(aihc_models.DescribeServiceStatusRequest())

    def test_describe_service_webterminal(self):
        self.client.describe_service_webterminal(aihc_models.DescribeServiceWebterminalRequest())

    def test_describe_services(self):
        self.client.describe_services(aihc_models.DescribeServicesRequest())

    def test_disable_service_pod(self):
        self.client.disable_service_pod(aihc_models.DisableServicePodRequest())

    def test_modify_dataset(self):
        self.client.modify_dataset(aihc_models.ModifyDatasetRequest())

    def test_modify_job(self):
        self.client.modify_job(aihc_models.ModifyJobRequest())

    def test_modify_model(self):
        self.client.modify_model(aihc_models.ModifyModelRequest())

    def test_modify_service(self):
        self.client.modify_service(aihc_models.ModifyServiceRequest())

    def test_modify_service_net_config(self):
        self.client.modify_service_net_config(aihc_models.ModifyServiceNetConfigRequest())

    def test_modify_service_replicas(self):
        self.client.modify_service_replicas(aihc_models.ModifyServiceReplicasRequest())

    def test_stop_job(self):
        self.client.stop_job(aihc_models.StopJobRequest())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(AihcClientTest("test_batch_stop_training_tasks_v2"))
    suite.addTest(AihcClientTest("test_create_dataset"))
    suite.addTest(AihcClientTest("test_create_dataset_version"))
    suite.addTest(AihcClientTest("test_create_group_service"))
    suite.addTest(AihcClientTest("test_create_job"))
    suite.addTest(AihcClientTest("test_create_model"))
    suite.addTest(AihcClientTest("test_create_model_version"))
    suite.addTest(AihcClientTest("test_create_service"))
    suite.addTest(AihcClientTest("test_delete_dataset"))
    suite.addTest(AihcClientTest("test_delete_dataset_version"))
    suite.addTest(AihcClientTest("test_delete_group_service"))
    suite.addTest(AihcClientTest("test_delete_job"))
    suite.addTest(AihcClientTest("test_delete_model"))
    suite.addTest(AihcClientTest("test_delete_model_version"))
    suite.addTest(AihcClientTest("test_delete_service"))
    suite.addTest(AihcClientTest("test_delete_service_pod"))
    suite.addTest(AihcClientTest("test_describe_dataset"))
    suite.addTest(AihcClientTest("test_describe_dataset_version"))
    suite.addTest(AihcClientTest("test_describe_dataset_versions"))
    suite.addTest(AihcClientTest("test_describe_datasets"))
    suite.addTest(AihcClientTest("test_describe_group_service"))
    suite.addTest(AihcClientTest("test_describe_group_service_access"))
    suite.addTest(AihcClientTest("test_describe_group_services"))
    suite.addTest(AihcClientTest("test_describe_job"))
    suite.addTest(AihcClientTest("test_describe_job_events"))
    suite.addTest(AihcClientTest("test_describe_job_logs"))
    suite.addTest(AihcClientTest("test_describe_job_metrics"))
    suite.addTest(AihcClientTest("test_describe_job_nodes"))
    suite.addTest(AihcClientTest("test_describe_job_webterminal"))
    suite.addTest(AihcClientTest("test_describe_jobs"))
    suite.addTest(AihcClientTest("test_describe_model"))
    suite.addTest(AihcClientTest("test_describe_model_version"))
    suite.addTest(AihcClientTest("test_describe_model_versions"))
    suite.addTest(AihcClientTest("test_describe_models"))
    suite.addTest(AihcClientTest("test_describe_pod_events"))
    suite.addTest(AihcClientTest("test_describe_service"))
    suite.addTest(AihcClientTest("test_describe_service_changelog"))
    suite.addTest(AihcClientTest("test_describe_service_changelogs"))
    suite.addTest(AihcClientTest("test_describe_service_logs"))
    suite.addTest(AihcClientTest("test_describe_service_pod_groups"))
    suite.addTest(AihcClientTest("test_describe_service_pods"))
    suite.addTest(AihcClientTest("test_describe_service_status"))
    suite.addTest(AihcClientTest("test_describe_service_webterminal"))
    suite.addTest(AihcClientTest("test_describe_services"))
    suite.addTest(AihcClientTest("test_disable_service_pod"))
    suite.addTest(AihcClientTest("test_modify_dataset"))
    suite.addTest(AihcClientTest("test_modify_job"))
    suite.addTest(AihcClientTest("test_modify_model"))
    suite.addTest(AihcClientTest("test_modify_service"))
    suite.addTest(AihcClientTest("test_modify_service_net_config"))
    suite.addTest(AihcClientTest("test_modify_service_replicas"))
    suite.addTest(AihcClientTest("test_stop_job"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
