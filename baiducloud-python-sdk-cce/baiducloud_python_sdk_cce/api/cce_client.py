"""
Example for cce client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_cce.models.batch_create_diagnosis_tasks_response import BatchCreateDiagnosisTasksResponse
from baiducloud_python_sdk_cce.models.check_auxiliary_ipcidr_response import CheckAuxiliaryIPCIDRResponse
from baiducloud_python_sdk_cce.models.check_cluster_ipcidr_response import CheckClusterIPCIDRResponse
from baiducloud_python_sdk_cce.models.check_container_network_cidr_response import CheckContainerNetworkCIDRResponse
from baiducloud_python_sdk_cce.models.create_a_cluster_v2_response import CreateAClusterV2Response
from baiducloud_python_sdk_cce.models.create_a_shrinking_node_group_task_v2_response import (
    CreateAShrinkingNodeGroupTaskV2Response,
)
from baiducloud_python_sdk_cce.models.create_an_autoscaler_v2_response import CreateAnAutoscalerV2Response
from baiducloud_python_sdk_cce.models.create_diagnosis_task_response import CreateDiagnosisTaskResponse
from baiducloud_python_sdk_cce.models.create_expansion_node_group_task_v2_response import (
    CreateExpansionNodeGroupTaskV2Response,
)
from baiducloud_python_sdk_cce.models.create_inspection_response import CreateInspectionResponse
from baiducloud_python_sdk_cce.models.create_node_group_v2_response import CreateNodeGroupV2Response
from baiducloud_python_sdk_cce.models.delete_cluster_response import DeleteClusterResponse
from baiducloud_python_sdk_cce.models.delete_node_group_v2_response import DeleteNodeGroupV2Response
from baiducloud_python_sdk_cce.models.delete_nodes_cluster_scaling_v2_response import (
    DeleteNodesClusterScalingV2Response,
)
from baiducloud_python_sdk_cce.models.get_admin_kubeconfig_response import GetAdminKubeconfigResponse
from baiducloud_python_sdk_cce.models.get_cluster_response import GetClusterResponse
from baiducloud_python_sdk_cce.models.get_cluster_event_steps_response import GetClusterEventStepsResponse
from baiducloud_python_sdk_cce.models.get_component_status_v2_response import GetComponentStatusV2Response
from baiducloud_python_sdk_cce.models.get_diagnosis_report_detail_response import GetDiagnosisReportDetailResponse
from baiducloud_python_sdk_cce.models.get_inspection_subscription_config_response import (
    GetInspectionSubscriptionConfigResponse,
)
from baiducloud_python_sdk_cce.models.get_latest_report_response import GetLatestReportResponse
from baiducloud_python_sdk_cce.models.get_node_details_v2_response import GetNodeDetailsV2Response
from baiducloud_python_sdk_cce.models.get_node_group_details_v2_response import GetNodeGroupDetailsV2Response
from baiducloud_python_sdk_cce.models.get_package_list_v2_response import GetPackageListV2Response
from baiducloud_python_sdk_cce.models.get_report_by_task_id_response import GetReportByTaskIDResponse
from baiducloud_python_sdk_cce.models.get_report_config_response import GetReportConfigResponse
from baiducloud_python_sdk_cce.models.get_report_list_response import GetReportListResponse
from baiducloud_python_sdk_cce.models.get_task_list_v2_response import GetTaskListV2Response
from baiducloud_python_sdk_cce.models.get_the_list_of_cluster_node_groups_v2_response import (
    GetTheListOfClusterNodeGroupsV2Response,
)
from baiducloud_python_sdk_cce.models.get_the_list_of_cluster_nodes_v2_response import (
    GetTheListOfClusterNodesV2Response,
)
from baiducloud_python_sdk_cce.models.install_addon_response import InstallAddonResponse
from baiducloud_python_sdk_cce.models.list_clusters_response import ListClustersResponse
from baiducloud_python_sdk_cce.models.list_diagnosis_reports_response import ListDiagnosisReportsResponse
from baiducloud_python_sdk_cce.models.modify_ig_auto_scaler_response import ModifyIGAutoScalerResponse
from baiducloud_python_sdk_cce.models.modify_node_group_node_shrink_protection_status_v2_response import (
    ModifyNodeGroupNodeShrinkProtectionStatusV2Response,
)
from baiducloud_python_sdk_cce.models.modify_the_number_of_node_replicas_in_a_node_group_v2_response import (
    ModifyTheNumberOfNodeReplicasInANodeGroupV2Response,
)
from baiducloud_python_sdk_cce.models.move_into_an_existing_node_v2_response import MoveIntoAnExistingNodeV2Response
from baiducloud_python_sdk_cce.models.query_the_configuration_of_autoscaler_v2_response import (
    QueryTheConfigurationOfAutoscalerV2Response,
)
from baiducloud_python_sdk_cce.models.recommend_cluster_ipcidr_response import RecommendClusterIPCIDRResponse
from baiducloud_python_sdk_cce.models.recommend_container_cidr_response import RecommendContainerCIDRResponse
from baiducloud_python_sdk_cce.models.retrieve_the_node_group_node_list_v2_response import (
    RetrieveTheNodeGroupNodeListV2Response,
)
from baiducloud_python_sdk_cce.models.steps_to_obtain_node_events_v2_response import StepsToObtainNodeEventsV2Response
from baiducloud_python_sdk_cce.models.synchronize_node_metadata_v2_response import SynchronizeNodeMetadataV2Response
from baiducloud_python_sdk_cce.models.un_install_addon_response import UnInstallAddonResponse
from baiducloud_python_sdk_cce.models.update_addon_response import UpdateAddonResponse
from baiducloud_python_sdk_cce.models.update_autoscaler_configuration_v2_response import (
    UpdateAutoscalerConfigurationV2Response,
)
from baiducloud_python_sdk_cce.models.update_cluster_cert_response import UpdateClusterCertResponse
from baiducloud_python_sdk_cce.models.update_cluster_delete_protec_response import UpdateClusterDeleteProtecResponse
from baiducloud_python_sdk_cce.models.update_cluster_disk_encryp_response import UpdateClusterDiskEncrypResponse
from baiducloud_python_sdk_cce.models.update_node_attributes_v2_response import UpdateNodeAttributesV2Response
from baiducloud_python_sdk_cce.models.upgrade_addon_response import UpgradeAddonResponse
from baiducloud_python_sdk_cce.models.view_task_details_v2_response import ViewTaskDetailsV2Response

_logger = logging.getLogger(__name__)


class CceClient(BceBaseClient):
    """
    cce base sdk client
    """

    CONSTANT_V2 = b'v2'

    CONSTANT_CLUSTER = b'cluster'

    CONSTANT_INSTANCEGROUPS = b'instancegroups'

    CONSTANT_INSPECTION_IS_RUNNING = b'inspection_is_running'

    CONSTANT_CLUSTER_I_D = b'[clusterID]'

    CONSTANT_INSTANCEGROUP = b'instancegroup'

    CONSTANT_INSTANCE_GROUP_I_D = b'[instanceGroupID]'

    CONSTANT_ATTACH_INSTANCES = b'attachInstances'

    CONSTANT_DIAGNOSIS = b'diagnosis'

    CONSTANT_REPORT = b'report'

    CONSTANT_ADDON = b'addon'

    CONSTANT_INSPECTION = b'inspection'

    CONSTANT_AUTOSCALER = b'autoscaler'

    CONSTANT_NET = b'net'

    CONSTANT_RECOMMEND_CONTAINER_CIDR = b'recommend_container_cidr'

    CONSTANT_KUBECONFIG = b'kubeconfig'

    CONSTANT_ADMIN = b'admin'

    CONSTANT_REPLICAS = b'replicas'

    CONSTANT_TASKS = b'tasks'

    CONSTANT_INSTANCES = b'instances'

    CONSTANT_SYNC = b'sync'

    CONSTANT_DIAGNOSES = b'diagnoses'

    CONSTANT_KMSENCRYPTION = b'kmsencryption'

    CONSTANT_INSTANCE = b'instance'

    CONSTANT_CHECK_AUXILIARYIP_CIDR = b'check_auxiliaryip_cidr'

    CONSTANT_UPGRADE = b'upgrade'

    CONSTANT_FORBIDDELETE = b'forbiddelete'

    CONSTANT_SCALEUP = b'scaleup'

    CONSTANT_INSPECTIONS = b'inspections'

    CONSTANT_INSTANCE_SCALE_DOWN = b'instanceScaleDown'

    CONSTANT_RECOMMEND_CLUSTERIP_CIDR = b'recommend_clusterip_cidr'

    CONSTANT_APISERVERCERTSAN = b'apiservercertsan'

    CONSTANT_CHECK_CLUSTERIP_CIDR = b'check_clusterip_cidr'

    CONSTANT_INSPECTION_PLAN = b'inspection_plan'

    CONSTANT_API = b'api'

    CONSTANT_CCE = b'cce'

    CONSTANT_ARTIFACT_SERVICE = b'artifact-service'

    CONSTANT_V1 = b'v1'

    CONSTANT_MACHINE_SPECS = b'machine-specs'

    CONSTANT_INSPECTION_REPORTER_TYPE = b'inspection_reporter_type'

    CONSTANT_EVENT = b'event'

    CONSTANT_INSPECTION_ITEMS = b'inspection_items'

    CONSTANT_TASK = b'task'

    CONSTANT_INSPECTION_LATEST_REPORT = b'inspection_latest_report'

    CONSTANT_CHECK_CONTAINER_NETWORK_CIDR = b'check_container_network_cidr'

    CONSTANT_CLUSTERS = b'clusters'

    CONSTANT_SCALEDOWN = b'scaledown'

    def __init__(self, config=None):
        """
        Initialize the cce client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def batch_create_diagnosis_tasks(self, request, config=None):
        """
        batch_create_diagnosis_tasks

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing BatchCreateDiagnosisTasksResponse data
        :rtype: BatchCreateDiagnosisTasksResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_DIAGNOSES
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=BatchCreateDiagnosisTasksResponse,
        )

    def check_auxiliary_ipcidr(self, request, config=None):
        """
        check_auxiliary_ipcidr

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CheckAuxiliaryIPCIDRResponse data
        :rtype: CheckAuxiliaryIPCIDRResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_NET, CceClient.CONSTANT_CHECK_AUXILIARYIP_CIDR
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CheckAuxiliaryIPCIDRResponse,
        )

    def check_cluster_ipcidr(self, request, config=None):
        """
        check_cluster_ipcidr

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CheckClusterIPCIDRResponse data
        :rtype: CheckClusterIPCIDRResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_NET, CceClient.CONSTANT_CHECK_CLUSTERIP_CIDR
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CheckClusterIPCIDRResponse,
        )

    def check_container_network_cidr(self, request, config=None):
        """
        check_container_network_cidr

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CheckContainerNetworkCIDRResponse data
        :rtype: CheckContainerNetworkCIDRResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_NET, CceClient.CONSTANT_CHECK_CONTAINER_NETWORK_CIDR
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CheckContainerNetworkCIDRResponse,
        )

    def create_a_cluster_v2(self, request, config=None):
        """
        create_a_cluster_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAClusterV2Response data
        :rtype: CreateAClusterV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateAClusterV2Response,
        )

    def create_a_shrinking_node_group_task_v2(self, request, config=None):
        """
        create_a_shrinking_node_group_task_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAShrinkingNodeGroupTaskV2Response data
        :rtype: CreateAShrinkingNodeGroupTaskV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
            CceClient.CONSTANT_SCALEDOWN,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateAShrinkingNodeGroupTaskV2Response,
        )

    def create_an_autoscaler_v2(self, request, config=None):
        """
        create_an_autoscaler_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAnAutoscalerV2Response data
        :rtype: CreateAnAutoscalerV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_AUTOSCALER, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, config=merged_config, model=CreateAnAutoscalerV2Response
        )

    def create_diagnosis_task(self, request, config=None):
        """
        create_diagnosis_task

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDiagnosisTaskResponse data
        :rtype: CreateDiagnosisTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_DIAGNOSIS
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateDiagnosisTaskResponse,
        )

    def create_expansion_node_group_task_v2(self, request, config=None):
        """
        create_expansion_node_group_task_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateExpansionNodeGroupTaskV2Response data
        :rtype: CreateExpansionNodeGroupTaskV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
            CceClient.CONSTANT_SCALEUP,
        )
        headers = None
        params = {}
        if request.up_to_replicas is not None:
            params['upToReplicas'] = request.up_to_replicas
        if request.up_replicas is not None:
            params['upReplicas'] = request.up_replicas
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            params=params,
            config=merged_config,
            model=CreateExpansionNodeGroupTaskV2Response,
        )

    def create_inspection(self, request, config=None):
        """
        create_inspection

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateInspectionResponse data
        :rtype: CreateInspectionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_INSPECTION
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, config=merged_config, model=CreateInspectionResponse)

    def create_node_group_v2(self, request, config=None):
        """
        create_node_group_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateNodeGroupV2Response data
        :rtype: CreateNodeGroupV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateNodeGroupV2Response,
        )

    def delete_cluster(self, request, config=None):
        """
        delete_cluster

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteClusterResponse data
        :rtype: DeleteClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id)
        headers = None
        params = {}
        if request.delete_resource is not None:
            params['deleteResource'] = request.delete_resource
        if request.delete_cds_snapshot is not None:
            params['deleteCDSSnapshot'] = request.delete_cds_snapshot
        if request.move_out is not None:
            params['moveOut'] = request.move_out
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.DELETE, path=path, params=params, config=merged_config, model=DeleteClusterResponse
        )

    def delete_node_group_v2(self, request, config=None):
        """
        delete_node_group_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteNodeGroupV2Response data
        :rtype: DeleteNodeGroupV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
        )
        headers = None
        params = {}
        if request.delete_instances is not None:
            params['deleteInstances'] = request.delete_instances
        if request.release_all_resource is not None:
            params['releaseAllResource'] = request.release_all_resource
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.DELETE, path=path, params=params, config=merged_config, model=DeleteNodeGroupV2Response
        )

    def delete_nodes_cluster_scaling_v2(self, request, config=None):
        """
        delete_nodes_cluster_scaling_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteNodesClusterScalingV2Response data
        :rtype: DeleteNodesClusterScalingV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_INSTANCES
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=DeleteNodesClusterScalingV2Response,
        )

    def get_admin_kubeconfig(self, request, config=None):
        """
        get_admin_kubeconfig

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetAdminKubeconfigResponse data
        :rtype: GetAdminKubeconfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_KUBECONFIG,
            request.cluster_id,
            CceClient.CONSTANT_ADMIN,
            request.type,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetAdminKubeconfigResponse)

    def get_cluster(self, request, config=None):
        """
        get_cluster

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetClusterResponse data
        :rtype: GetClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetClusterResponse)

    def get_cluster_event_steps(self, request, config=None):
        """
        get_cluster_event_steps

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetClusterEventStepsResponse data
        :rtype: GetClusterEventStepsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_EVENT, CceClient.CONSTANT_CLUSTER, request.cluster_id
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetClusterEventStepsResponse
        )

    def get_component_status_v2(self, request, config=None):
        """
        get_component_status_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetComponentStatusV2Response data
        :rtype: GetComponentStatusV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_ADDON
        )
        headers = None
        params = {}
        if request.addons is not None:
            params['addons'] = request.addons
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetComponentStatusV2Response
        )

    def get_diagnosis_report_detail(self, request, config=None):
        """
        get_diagnosis_report_detail

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetDiagnosisReportDetailResponse data
        :rtype: GetDiagnosisReportDetailResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_DIAGNOSIS,
            request.task_id,
            CceClient.CONSTANT_REPORT,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetDiagnosisReportDetailResponse
        )

    def get_inspection_items(self, request, config=None):
        """
        get_inspection_items

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_ITEMS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config)

    def get_inspection_subscription_config(self, request, config=None):
        """
        get_inspection_subscription_config

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetInspectionSubscriptionConfigResponse data
        :rtype: GetInspectionSubscriptionConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_PLAN,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetInspectionSubscriptionConfigResponse
        )

    def get_latest_report(self, request, config=None):
        """
        get_latest_report

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetLatestReportResponse data
        :rtype: GetLatestReportResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_LATEST_REPORT,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetLatestReportResponse)

    def get_node_details_v2(self, request, config=None):
        """
        get_node_details_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetNodeDetailsV2Response data
        :rtype: GetNodeDetailsV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCE,
            request.instance_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetNodeDetailsV2Response)

    def get_node_group_details_v2(self, request, config=None):
        """
        get_node_group_details_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetNodeGroupDetailsV2Response data
        :rtype: GetNodeGroupDetailsV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetNodeGroupDetailsV2Response
        )

    def get_package_list_v2(self, request, config=None):
        """
        get_package_list_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetPackageListV2Response data
        :rtype: GetPackageListV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_API,
            CceClient.CONSTANT_CCE,
            CceClient.CONSTANT_ARTIFACT_SERVICE,
            CceClient.CONSTANT_V1,
            CceClient.CONSTANT_MACHINE_SPECS,
        )
        headers = None
        params = {}
        if request.type is not None:
            params['type'] = request.type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=GetPackageListV2Response,
        )

    def get_report_by_task_id(self, request, config=None):
        """
        get_report_by_task_id

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetReportByTaskIDResponse data
        :rtype: GetReportByTaskIDResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION,
            request.task_id,
            CceClient.CONSTANT_REPORT,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetReportByTaskIDResponse)

    def get_report_config(self, request, config=None):
        """
        get_report_config

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetReportConfigResponse data
        :rtype: GetReportConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_REPORTER_TYPE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetReportConfigResponse)

    def get_report_list(self, request, config=None):
        """
        get_report_list

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetReportListResponse data
        :rtype: GetReportListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_INSPECTIONS
        )
        headers = None
        params = {}
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.order is not None:
            params['order'] = request.order
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.inspection_type is not None:
            params['inspectionType'] = request.inspection_type
        if request.inspection_status is not None:
            params['inspectionStatus'] = request.inspection_status
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetReportListResponse
        )

    def get_task_list_v2(self, request, config=None):
        """
        get_task_list_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetTaskListV2Response data
        :rtype: GetTaskListV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_TASKS, request.task_type)
        headers = None
        params = {}
        if request.target_id is not None:
            params['targetID'] = request.target_id
        if request.operation_type is not None:
            params['operationType'] = request.operation_type
        if request.phase is not None:
            params['phase'] = request.phase
        if request.order is not None:
            params['order'] = request.order
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetTaskListV2Response
        )

    def get_the_list_of_cluster_node_groups_v2(self, request, config=None):
        """
        get_the_list_of_cluster_node_groups_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetTheListOfClusterNodeGroupsV2Response data
        :rtype: GetTheListOfClusterNodeGroupsV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUPS,
        )
        headers = None
        params = {}
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.keyword_type is not None:
            params['keywordType'] = request.keyword_type
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.autoscaler_enabled is not None:
            params['autoscalerEnabled'] = request.autoscaler_enabled
        if request.charging_type is not None:
            params['chargingType'] = request.charging_type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            model=GetTheListOfClusterNodeGroupsV2Response,
        )

    def get_the_list_of_cluster_nodes_v2(self, request, config=None):
        """
        get_the_list_of_cluster_nodes_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetTheListOfClusterNodesV2Response data
        :rtype: GetTheListOfClusterNodesV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_INSTANCES
        )
        headers = None
        params = {}
        if request.keyword_type is not None:
            params['keywordType'] = request.keyword_type
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.order is not None:
            params['order'] = request.order
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetTheListOfClusterNodesV2Response
        )

    def has_inspecting_task(self, request, config=None):
        """
        has_inspecting_task

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_IS_RUNNING,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config)

    def install_addon(self, request, config=None):
        """
        install_addon

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing InstallAddonResponse data
        :rtype: InstallAddonResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_ADDON
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=InstallAddonResponse,
        )

    def list_clusters(self, request, config=None):
        """
        list_clusters

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListClustersResponse data
        :rtype: ListClustersResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTERS)
        headers = None
        params = {}
        if request.keyword_type is not None:
            params['keywordType'] = request.keyword_type
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.order is not None:
            params['order'] = request.order
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListClustersResponse
        )

    def list_diagnosis_reports(self, request, config=None):
        """
        list_diagnosis_reports

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListDiagnosisReportsResponse data
        :rtype: ListDiagnosisReportsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_DIAGNOSES
        )
        headers = None
        params = {}
        if request.type is not None:
            params['type'] = request.type
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.order is not None:
            params['order'] = request.order
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.result_filter is not None:
            params['resultFilter'] = request.result_filter
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListDiagnosisReportsResponse
        )

    def modify_ig_auto_scaler(self, request, config=None):
        """
        modify_ig_auto_scaler

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyIGAutoScalerResponse data
        :rtype: ModifyIGAutoScalerResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
            CceClient.CONSTANT_AUTOSCALER,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=ModifyIGAutoScalerResponse,
        )

    def modify_node_group_node_shrink_protection_status_v2(self, request, config=None):
        """
        modify_node_group_node_shrink_protection_status_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyNodeGroupNodeShrinkProtectionStatusV2Response data
        :rtype: ModifyNodeGroupNodeShrinkProtectionStatusV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCE_SCALE_DOWN,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=ModifyNodeGroupNodeShrinkProtectionStatusV2Response,
        )

    def modify_the_number_of_node_replicas_in_a_node_group_v2(self, request, config=None):
        """
        modify_the_number_of_node_replicas_in_a_node_group_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyTheNumberOfNodeReplicasInANodeGroupV2Response data
        :rtype: ModifyTheNumberOfNodeReplicasInANodeGroupV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
            CceClient.CONSTANT_REPLICAS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=ModifyTheNumberOfNodeReplicasInANodeGroupV2Response,
        )

    def move_into_an_existing_node_v2(self, request, config=None):
        """
        move_into_an_existing_node_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing MoveIntoAnExistingNodeV2Response data
        :rtype: MoveIntoAnExistingNodeV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            CceClient.CONSTANT_CLUSTER_I_D,
            CceClient.CONSTANT_INSTANCEGROUP,
            CceClient.CONSTANT_INSTANCE_GROUP_I_D,
            CceClient.CONSTANT_ATTACH_INSTANCES,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=MoveIntoAnExistingNodeV2Response,
        )

    def query_the_configuration_of_autoscaler_v2(self, request, config=None):
        """
        query_the_configuration_of_autoscaler_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTheConfigurationOfAutoscalerV2Response data
        :rtype: QueryTheConfigurationOfAutoscalerV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_AUTOSCALER, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=QueryTheConfigurationOfAutoscalerV2Response
        )

    def recommend_cluster_ipcidr(self, request, config=None):
        """
        recommend_cluster_ipcidr

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing RecommendClusterIPCIDRResponse data
        :rtype: RecommendClusterIPCIDRResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_NET, CceClient.CONSTANT_RECOMMEND_CLUSTERIP_CIDR
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=RecommendClusterIPCIDRResponse,
        )

    def recommend_container_cidr(self, request, config=None):
        """
        recommend_container_cidr

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing RecommendContainerCIDRResponse data
        :rtype: RecommendContainerCIDRResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_NET, CceClient.CONSTANT_RECOMMEND_CONTAINER_CIDR
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=RecommendContainerCIDRResponse,
        )

    def retrieve_the_node_group_node_list_v2(self, request, config=None):
        """
        retrieve_the_node_group_node_list_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing RetrieveTheNodeGroupNodeListV2Response data
        :rtype: RetrieveTheNodeGroupNodeListV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCEGROUP,
            request.instance_group_id,
            CceClient.CONSTANT_INSTANCES,
        )
        headers = None
        params = {}
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            model=RetrieveTheNodeGroupNodeListV2Response,
        )

    def steps_to_obtain_node_events_v2(self, request, config=None):
        """
        steps_to_obtain_node_events_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StepsToObtainNodeEventsV2Response data
        :rtype: StepsToObtainNodeEventsV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_EVENT, CceClient.CONSTANT_INSTANCE, request.instance_id
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=StepsToObtainNodeEventsV2Response
        )

    def synchronize_node_metadata_v2(self, request, config=None):
        """
        synchronize_node_metadata_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SynchronizeNodeMetadataV2Response data
        :rtype: SynchronizeNodeMetadataV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_SYNC,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCES,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, config=merged_config, model=SynchronizeNodeMetadataV2Response
        )

    def un_install_addon(self, request, config=None):
        """
        un_install_addon

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UnInstallAddonResponse data
        :rtype: UnInstallAddonResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_ADDON
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.DELETE,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UnInstallAddonResponse,
        )

    def update_addon(self, request, config=None):
        """
        update_addon

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAddonResponse data
        :rtype: UpdateAddonResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_CLUSTER, request.cluster_id, CceClient.CONSTANT_ADDON
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config, model=UpdateAddonResponse
        )

    def update_autoscaler_configuration_v2(self, request, config=None):
        """
        update_autoscaler_configuration_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAutoscalerConfigurationV2Response data
        :rtype: UpdateAutoscalerConfigurationV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_AUTOSCALER, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateAutoscalerConfigurationV2Response,
        )

    def update_cluster_cert(self, request, config=None):
        """
        update_cluster_cert

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateClusterCertResponse data
        :rtype: UpdateClusterCertResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_APISERVERCERTSAN,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateClusterCertResponse,
        )

    def update_cluster_delete_protec(self, request, config=None):
        """
        update_cluster_delete_protec

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateClusterDeleteProtecResponse data
        :rtype: UpdateClusterDeleteProtecResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_FORBIDDELETE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateClusterDeleteProtecResponse,
        )

    def update_cluster_disk_encryp(self, request, config=None):
        """
        update_cluster_disk_encryp

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateClusterDiskEncrypResponse data
        :rtype: UpdateClusterDiskEncrypResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_KMSENCRYPTION,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateClusterDiskEncrypResponse,
        )

    def update_inspection_items(self, request, config=None):
        """
        update_inspection_items

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_ITEMS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, config=merged_config)

    def update_inspection_subscription_config(self, request, config=None):
        """
        update_inspection_subscription_config

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSPECTION_PLAN,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config)

    def update_node_attributes_v2(self, request, config=None):
        """
        update_node_attributes_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateNodeAttributesV2Response data
        :rtype: UpdateNodeAttributesV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_INSTANCE,
            request.instance_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateNodeAttributesV2Response,
        )

    def upgrade_addon(self, request, config=None):
        """
        upgrade_addon

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpgradeAddonResponse data
        :rtype: UpgradeAddonResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CceClient.CONSTANT_V2,
            CceClient.CONSTANT_CLUSTER,
            request.cluster_id,
            CceClient.CONSTANT_ADDON,
            CceClient.CONSTANT_UPGRADE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpgradeAddonResponse,
        )

    def view_task_details_v2(self, request, config=None):
        """
        view_task_details_v2

        :param request: Request entity containing all parameters
        :type request: CceClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ViewTaskDetailsV2Response data
        :rtype: ViewTaskDetailsV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CceClient.CONSTANT_V2, CceClient.CONSTANT_TASK, request.task_type, request.task_id
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=ViewTaskDetailsV2Response)

    def _merge_config(self, config=None):
        """
        :param config:
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        """
        if config is None:
            return self.config
        else:
            new_config = copy.copy(self.config)
            new_config.merge_non_none_values(config)
            return new_config

    def _send_request(
        self, http_method, path, body=None, headers=None, params=None, config=None, body_parser=None, model=None
    ):
        """
        Send an HTTP request to the service endpoint.

        :param http_method: HTTP method (GET, POST, PUT, DELETE, etc.)
        :type http_method: bytes
        :param path: Request path
        :type path: bytes
        :param body: Optional request body
        :type body: str or bytes
        :param headers: Optional HTTP headers
        :type headers: dict
        :param params: Optional query parameters
        :type params: dict
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration
        :param body_parser: Optional custom body parser function
        :type body_parser: callable
        :param model: Optional response model class for deserialization
        :type model: class

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network connection failure, SSL errors, etc.)
        :raises BceServerError: Server returned error response
        """
        config = self._merge_config(config)
        if body_parser is None:
            body_parser = handler.parse_json
        if headers is None:
            headers = {b'Accept': b'*/*', b'Content-Type': b'application/json;charset=utf-8'}
        sign_fn, params = self._choose_signer(config, params)
        return bce_http_client.send_request(
            config, sign_fn, [handler.parse_error, body_parser], http_method, path, body, headers, params, model=model
        )
