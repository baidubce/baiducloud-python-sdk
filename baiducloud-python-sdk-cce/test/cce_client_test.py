import unittest

from baiducloud_python_sdk_core.auth.bce_credentials import BceCredentials
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_cce.api.cce_client import CceClient
from baiducloud_python_sdk_cce import models as cce_models


class CceClientTest(unittest.TestCase):
    """CceClient unit test stubs"""

    def setUp(self):
        """
        set up
        """
        HOST = b''
        AK = b''
        SK = b''

        # ==== AK/SK 鉴权 ====
        config = BceClientConfiguration(credentials=BceCredentials(AK, SK), endpoint=HOST)

        self.client = CceClient(config)

    def tearDown(self):
        """
        tear down
        """
        self.the_client = None

    def test_batch_create_diagnosis_tasks(self):
        self.client.batch_create_diagnosis_tasks(cce_models.BatchCreateDiagnosisTasksRequest())

    def test_check_auxiliary_ipcidr(self):
        self.client.check_auxiliary_ipcidr(cce_models.CheckAuxiliaryIPCIDRRequest())

    def test_check_cluster_ipcidr(self):
        self.client.check_cluster_ipcidr(cce_models.CheckClusterIPCIDRRequest())

    def test_check_container_network_cidr(self):
        self.client.check_container_network_cidr(cce_models.CheckContainerNetworkCIDRRequest())

    def test_create_a_cluster_v2(self):
        self.client.create_a_cluster_v2(cce_models.CreateAClusterV2Request())

    def test_create_a_shrinking_node_group_task_v2(self):
        self.client.create_a_shrinking_node_group_task_v2(cce_models.CreateAShrinkingNodeGroupTaskV2Request())

    def test_create_an_autoscaler_v2(self):
        self.client.create_an_autoscaler_v2(cce_models.CreateAnAutoscalerV2Request())

    def test_create_diagnosis_task(self):
        self.client.create_diagnosis_task(cce_models.CreateDiagnosisTaskRequest())

    def test_create_expansion_node_group_task_v2(self):
        self.client.create_expansion_node_group_task_v2(cce_models.CreateExpansionNodeGroupTaskV2Request())

    def test_create_inspection(self):
        self.client.create_inspection(cce_models.CreateInspectionRequest())

    def test_create_node_group_v2(self):
        self.client.create_node_group_v2(cce_models.CreateNodeGroupV2Request())

    def test_delete_cluster(self):
        self.client.delete_cluster(cce_models.DeleteClusterRequest())

    def test_delete_node_group_v2(self):
        self.client.delete_node_group_v2(cce_models.DeleteNodeGroupV2Request())

    def test_delete_nodes_cluster_scaling_v2(self):
        self.client.delete_nodes_cluster_scaling_v2(cce_models.DeleteNodesClusterScalingV2Request())

    def test_get_admin_kubeconfig(self):
        self.client.get_admin_kubeconfig(cce_models.GetAdminKubeconfigRequest())

    def test_get_cluster(self):
        self.client.get_cluster(cce_models.GetClusterRequest())

    def test_get_cluster_event_steps(self):
        self.client.get_cluster_event_steps(cce_models.GetClusterEventStepsRequest())

    def test_get_component_status_v2(self):
        self.client.get_component_status_v2(cce_models.GetComponentStatusV2Request())

    def test_get_diagnosis_report_detail(self):
        self.client.get_diagnosis_report_detail(cce_models.GetDiagnosisReportDetailRequest())

    def test_get_inspection_items(self):
        self.client.get_inspection_items(cce_models.GetInspectionItemsRequest())

    def test_get_inspection_subscription_config(self):
        self.client.get_inspection_subscription_config(cce_models.GetInspectionSubscriptionConfigRequest())

    def test_get_latest_report(self):
        self.client.get_latest_report(cce_models.GetLatestReportRequest())

    def test_get_node_details_v2(self):
        self.client.get_node_details_v2(cce_models.GetNodeDetailsV2Request())

    def test_get_node_group_details_v2(self):
        self.client.get_node_group_details_v2(cce_models.GetNodeGroupDetailsV2Request())

    def test_get_package_list_v2(self):
        self.client.get_package_list_v2(cce_models.GetPackageListV2Request())

    def test_get_report_by_task_id(self):
        self.client.get_report_by_task_id(cce_models.GetReportByTaskIdRequest())

    def test_get_report_config(self):
        self.client.get_report_config(cce_models.GetReportConfigRequest())

    def test_get_report_list(self):
        self.client.get_report_list(cce_models.GetReportListRequest())

    def test_get_task_list_v2(self):
        self.client.get_task_list_v2(cce_models.GetTaskListV2Request())

    def test_get_the_list_of_cluster_node_groups_v2(self):
        self.client.get_the_list_of_cluster_node_groups_v2(cce_models.GetTheListOfClusterNodeGroupsV2Request())

    def test_get_the_list_of_cluster_nodes_v2(self):
        self.client.get_the_list_of_cluster_nodes_v2(cce_models.GetTheListOfClusterNodesV2Request())

    def test_has_inspecting_task(self):
        self.client.has_inspecting_task(cce_models.HasInspectingTaskRequest())

    def test_install_addon(self):
        self.client.install_addon(cce_models.InstallAddonRequest())

    def test_list_clusters(self):
        self.client.list_clusters(cce_models.ListClustersRequest())

    def test_list_diagnosis_reports(self):
        self.client.list_diagnosis_reports(cce_models.ListDiagnosisReportsRequest())

    def test_modify_ig_auto_scaler(self):
        self.client.modify_ig_auto_scaler(cce_models.ModifyIGAutoScalerRequest())

    def test_modify_node_group_node_shrink_protection_status_v2(self):
        self.client.modify_node_group_node_shrink_protection_status_v2(
            cce_models.ModifyNodeGroupNodeShrinkProtectionStatusV2Request()
        )

    def test_modify_the_number_of_node_replicas_in_a_node_group_v2(self):
        self.client.modify_the_number_of_node_replicas_in_a_node_group_v2(
            cce_models.ModifyTheNumberOfNodeReplicasInANodeGroupV2Request()
        )

    def test_move_into_an_existing_node_v2(self):
        self.client.move_into_an_existing_node_v2(cce_models.MoveIntoAnExistingNodeV2Request())

    def test_query_the_configuration_of_autoscaler_v2(self):
        self.client.query_the_configuration_of_autoscaler_v2(cce_models.QueryTheConfigurationOfAutoscalerV2Request())

    def test_recommend_cluster_ipcidr(self):
        self.client.recommend_cluster_ipcidr(cce_models.RecommendClusterIPCIDRRequest())

    def test_recommend_container_cidr(self):
        self.client.recommend_container_cidr(cce_models.RecommendContainerCIDRRequest())

    def test_retrieve_the_node_group_node_list_v2(self):
        self.client.retrieve_the_node_group_node_list_v2(cce_models.RetrieveTheNodeGroupNodeListV2Request())

    def test_steps_to_obtain_node_events_v2(self):
        self.client.steps_to_obtain_node_events_v2(cce_models.StepsToObtainNodeEventsV2Request())

    def test_synchronize_node_metadata_v2(self):
        self.client.synchronize_node_metadata_v2(cce_models.SynchronizeNodeMetadataV2Request())

    def test_un_install_addon(self):
        self.client.un_install_addon(cce_models.UnInstallAddonRequest())

    def test_update_addon(self):
        self.client.update_addon(cce_models.UpdateAddonRequest())

    def test_update_autoscaler_configuration_v2(self):
        self.client.update_autoscaler_configuration_v2(cce_models.UpdateAutoscalerConfigurationV2Request())

    def test_update_cluster_cert(self):
        self.client.update_cluster_cert(cce_models.UpdateClusterCertRequest())

    def test_update_cluster_delete_protec(self):
        self.client.update_cluster_delete_protec(cce_models.UpdateClusterDeleteProtecRequest())

    def test_update_cluster_disk_encryp(self):
        self.client.update_cluster_disk_encryp(cce_models.UpdateClusterDiskEncrypRequest())

    def test_update_inspection_items(self):
        self.client.update_inspection_items(cce_models.UpdateInspectionItemsRequest())

    def test_update_inspection_subscription_config(self):
        self.client.update_inspection_subscription_config(cce_models.UpdateInspectionSubscriptionConfigRequest())

    def test_update_node_attributes_v2(self):
        self.client.update_node_attributes_v2(cce_models.UpdateNodeAttributesV2Request())

    def test_upgrade_addon(self):
        self.client.upgrade_addon(cce_models.UpgradeAddonRequest())

    def test_view_task_details_v2(self):
        self.client.view_task_details_v2(cce_models.ViewTaskDetailsV2Request())


if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(CceClientTest("test_batch_create_diagnosis_tasks"))
    suite.addTest(CceClientTest("test_check_auxiliary_ipcidr"))
    suite.addTest(CceClientTest("test_check_cluster_ipcidr"))
    suite.addTest(CceClientTest("test_check_container_network_cidr"))
    suite.addTest(CceClientTest("test_create_a_cluster_v2"))
    suite.addTest(CceClientTest("test_create_a_shrinking_node_group_task_v2"))
    suite.addTest(CceClientTest("test_create_an_autoscaler_v2"))
    suite.addTest(CceClientTest("test_create_diagnosis_task"))
    suite.addTest(CceClientTest("test_create_expansion_node_group_task_v2"))
    suite.addTest(CceClientTest("test_create_inspection"))
    suite.addTest(CceClientTest("test_create_node_group_v2"))
    suite.addTest(CceClientTest("test_delete_cluster"))
    suite.addTest(CceClientTest("test_delete_node_group_v2"))
    suite.addTest(CceClientTest("test_delete_nodes_cluster_scaling_v2"))
    suite.addTest(CceClientTest("test_get_admin_kubeconfig"))
    suite.addTest(CceClientTest("test_get_cluster"))
    suite.addTest(CceClientTest("test_get_cluster_event_steps"))
    suite.addTest(CceClientTest("test_get_component_status_v2"))
    suite.addTest(CceClientTest("test_get_diagnosis_report_detail"))
    suite.addTest(CceClientTest("test_get_inspection_items"))
    suite.addTest(CceClientTest("test_get_inspection_subscription_config"))
    suite.addTest(CceClientTest("test_get_latest_report"))
    suite.addTest(CceClientTest("test_get_node_details_v2"))
    suite.addTest(CceClientTest("test_get_node_group_details_v2"))
    suite.addTest(CceClientTest("test_get_package_list_v2"))
    suite.addTest(CceClientTest("test_get_report_by_task_id"))
    suite.addTest(CceClientTest("test_get_report_config"))
    suite.addTest(CceClientTest("test_get_report_list"))
    suite.addTest(CceClientTest("test_get_task_list_v2"))
    suite.addTest(CceClientTest("test_get_the_list_of_cluster_node_groups_v2"))
    suite.addTest(CceClientTest("test_get_the_list_of_cluster_nodes_v2"))
    suite.addTest(CceClientTest("test_has_inspecting_task"))
    suite.addTest(CceClientTest("test_install_addon"))
    suite.addTest(CceClientTest("test_list_clusters"))
    suite.addTest(CceClientTest("test_list_diagnosis_reports"))
    suite.addTest(CceClientTest("test_modify_ig_auto_scaler"))
    suite.addTest(CceClientTest("test_modify_node_group_node_shrink_protection_status_v2"))
    suite.addTest(CceClientTest("test_modify_the_number_of_node_replicas_in_a_node_group_v2"))
    suite.addTest(CceClientTest("test_move_into_an_existing_node_v2"))
    suite.addTest(CceClientTest("test_query_the_configuration_of_autoscaler_v2"))
    suite.addTest(CceClientTest("test_recommend_cluster_ipcidr"))
    suite.addTest(CceClientTest("test_recommend_container_cidr"))
    suite.addTest(CceClientTest("test_retrieve_the_node_group_node_list_v2"))
    suite.addTest(CceClientTest("test_steps_to_obtain_node_events_v2"))
    suite.addTest(CceClientTest("test_synchronize_node_metadata_v2"))
    suite.addTest(CceClientTest("test_un_install_addon"))
    suite.addTest(CceClientTest("test_update_addon"))
    suite.addTest(CceClientTest("test_update_autoscaler_configuration_v2"))
    suite.addTest(CceClientTest("test_update_cluster_cert"))
    suite.addTest(CceClientTest("test_update_cluster_delete_protec"))
    suite.addTest(CceClientTest("test_update_cluster_disk_encryp"))
    suite.addTest(CceClientTest("test_update_inspection_items"))
    suite.addTest(CceClientTest("test_update_inspection_subscription_config"))
    suite.addTest(CceClientTest("test_update_node_attributes_v2"))
    suite.addTest(CceClientTest("test_upgrade_addon"))
    suite.addTest(CceClientTest("test_view_task_details_v2"))
    runner = unittest.TextTestRunner()
    runner.run(suite)
