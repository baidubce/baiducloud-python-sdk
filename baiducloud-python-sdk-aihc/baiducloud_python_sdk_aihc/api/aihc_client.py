"""
Example for aihc client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_aihc.models.batch_stop_training_tasks_v2_response import BatchStopTrainingTasksV2Response
from baiducloud_python_sdk_aihc.models.create_dataset_response import CreateDatasetResponse
from baiducloud_python_sdk_aihc.models.create_dataset_version_response import CreateDatasetVersionResponse
from baiducloud_python_sdk_aihc.models.create_group_service_response import CreateGroupServiceResponse
from baiducloud_python_sdk_aihc.models.create_job_response import CreateJobResponse
from baiducloud_python_sdk_aihc.models.create_model_response import CreateModelResponse
from baiducloud_python_sdk_aihc.models.create_model_version_response import CreateModelVersionResponse
from baiducloud_python_sdk_aihc.models.create_service_response import CreateServiceResponse
from baiducloud_python_sdk_aihc.models.delete_group_service_response import DeleteGroupServiceResponse
from baiducloud_python_sdk_aihc.models.delete_job_response import DeleteJobResponse
from baiducloud_python_sdk_aihc.models.delete_service_response import DeleteServiceResponse
from baiducloud_python_sdk_aihc.models.delete_service_pod_response import DeleteServicePodResponse
from baiducloud_python_sdk_aihc.models.describe_dataset_response import DescribeDatasetResponse
from baiducloud_python_sdk_aihc.models.describe_dataset_version_response import DescribeDatasetVersionResponse
from baiducloud_python_sdk_aihc.models.describe_dataset_versions_response import DescribeDatasetVersionsResponse
from baiducloud_python_sdk_aihc.models.describe_datasets_response import DescribeDatasetsResponse
from baiducloud_python_sdk_aihc.models.describe_group_service_response import DescribeGroupServiceResponse
from baiducloud_python_sdk_aihc.models.describe_group_service_access_response import DescribeGroupServiceAccessResponse
from baiducloud_python_sdk_aihc.models.describe_group_services_response import DescribeGroupServicesResponse
from baiducloud_python_sdk_aihc.models.describe_job_response import DescribeJobResponse
from baiducloud_python_sdk_aihc.models.describe_job_events_response import DescribeJobEventsResponse
from baiducloud_python_sdk_aihc.models.describe_job_logs_response import DescribeJobLogsResponse
from baiducloud_python_sdk_aihc.models.describe_job_metrics_response import DescribeJobMetricsResponse
from baiducloud_python_sdk_aihc.models.describe_job_nodes_response import DescribeJobNodesResponse
from baiducloud_python_sdk_aihc.models.describe_job_webterminal_response import DescribeJobWebterminalResponse
from baiducloud_python_sdk_aihc.models.describe_jobs_response import DescribeJobsResponse
from baiducloud_python_sdk_aihc.models.describe_model_response import DescribeModelResponse
from baiducloud_python_sdk_aihc.models.describe_model_version_response import DescribeModelVersionResponse
from baiducloud_python_sdk_aihc.models.describe_model_versions_response import DescribeModelVersionsResponse
from baiducloud_python_sdk_aihc.models.describe_models_response import DescribeModelsResponse
from baiducloud_python_sdk_aihc.models.describe_pod_events_response import DescribePodEventsResponse
from baiducloud_python_sdk_aihc.models.describe_service_response import DescribeServiceResponse
from baiducloud_python_sdk_aihc.models.describe_service_changelog_response import DescribeServiceChangelogResponse
from baiducloud_python_sdk_aihc.models.describe_service_changelogs_response import DescribeServiceChangelogsResponse
from baiducloud_python_sdk_aihc.models.describe_service_logs_response import DescribeServiceLogsResponse
from baiducloud_python_sdk_aihc.models.describe_service_pod_groups_response import DescribeServicePodGroupsResponse
from baiducloud_python_sdk_aihc.models.describe_service_pods_response import DescribeServicePodsResponse
from baiducloud_python_sdk_aihc.models.describe_service_status_response import DescribeServiceStatusResponse
from baiducloud_python_sdk_aihc.models.describe_service_webterminal_response import DescribeServiceWebterminalResponse
from baiducloud_python_sdk_aihc.models.describe_services_response import DescribeServicesResponse
from baiducloud_python_sdk_aihc.models.disable_service_pod_response import DisableServicePodResponse
from baiducloud_python_sdk_aihc.models.modify_job_response import ModifyJobResponse
from baiducloud_python_sdk_aihc.models.modify_service_response import ModifyServiceResponse
from baiducloud_python_sdk_aihc.models.modify_service_net_config_response import ModifyServiceNetConfigResponse
from baiducloud_python_sdk_aihc.models.modify_service_replicas_response import ModifyServiceReplicasResponse
from baiducloud_python_sdk_aihc.models.stop_job_response import StopJobResponse

_logger = logging.getLogger(__name__)


class AihcClient(BceBaseClient):
    """
    aihc base sdk client
    """

    def __init__(self, config=None):
        """
        Initialize the aihc client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def batch_stop_training_tasks_v2(self, request, config=None):
        """
        batch_stop_training_tasks_v2

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing BatchStopTrainingTasksV2Response data
        :rtype: BatchStopTrainingTasksV2Response

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'BatchStopJobs'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=BatchStopTrainingTasksV2Response,
        )

    def create_dataset(self, request, config=None):
        """
        create_dataset

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDatasetResponse data
        :rtype: CreateDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateDataset'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateDatasetResponse,
        )

    def create_dataset_version(self, request, config=None):
        """
        create_dataset_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDatasetVersionResponse data
        :rtype: CreateDatasetVersionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateDatasetVersion'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateDatasetVersionResponse,
        )

    def create_group_service(self, request, config=None):
        """
        create_group_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateGroupServiceResponse data
        :rtype: CreateGroupServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateGroupService'
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateGroupServiceResponse,
        )

    def create_job(self, request, config=None):
        """
        create_job

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateJobResponse data
        :rtype: CreateJobResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'CreateJob'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateJobResponse,
        )

    def create_model(self, request, config=None):
        """
        create_model

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateModelResponse data
        :rtype: CreateModelResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateModel'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateModelResponse,
        )

    def create_model_version(self, request, config=None):
        """
        create_model_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateModelVersionResponse data
        :rtype: CreateModelVersionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateModelVersion'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateModelVersionResponse,
        )

    def create_service(self, request, config=None):
        """
        create_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateServiceResponse data
        :rtype: CreateServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'CreateService'
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=CreateServiceResponse,
        )

    def delete_dataset(self, request, config=None):
        """
        delete_dataset

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteDataset'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, headers=headers, params=params, config=merged_config)

    def delete_dataset_version(self, request, config=None):
        """
        delete_dataset_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteDatasetVersion'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        if request.version_id is not None:
            params['versionId'] = request.version_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, headers=headers, params=params, config=merged_config)

    def delete_group_service(self, request, config=None):
        """
        delete_group_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteGroupServiceResponse data
        :rtype: DeleteGroupServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteGroupService'
        if request.service_group_id is not None:
            params['serviceGroupId'] = request.service_group_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DeleteGroupServiceResponse,
        )

    def delete_job(self, request, config=None):
        """
        delete_job

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteJobResponse data
        :rtype: DeleteJobResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DeleteJob'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DeleteJobResponse,
        )

    def delete_model(self, request, config=None):
        """
        delete_model

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteModel'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, headers=headers, params=params, config=merged_config)

    def delete_model_version(self, request, config=None):
        """
        delete_model_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteModelVersion'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        if request.version_id is not None:
            params['versionId'] = request.version_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, headers=headers, params=params, config=merged_config)

    def delete_service(self, request, config=None):
        """
        delete_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteServiceResponse data
        :rtype: DeleteServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteService'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DeleteServiceResponse,
        )

    def delete_service_pod(self, request, config=None):
        """
        delete_service_pod

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteServicePodResponse data
        :rtype: DeleteServicePodResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DeleteServicePod'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.instance_id is not None:
            params['instanceId'] = request.instance_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DeleteServicePodResponse,
        )

    def describe_dataset(self, request, config=None):
        """
        describe_dataset

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetResponse data
        :rtype: DescribeDatasetResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeDataset'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeDatasetResponse,
        )

    def describe_dataset_version(self, request, config=None):
        """
        describe_dataset_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetVersionResponse data
        :rtype: DescribeDatasetVersionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeDatasetVersion'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        if request.version_id is not None:
            params['versionId'] = request.version_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeDatasetVersionResponse,
        )

    def describe_dataset_versions(self, request, config=None):
        """
        describe_dataset_versions

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetVersionsResponse data
        :rtype: DescribeDatasetVersionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeDatasetVersions'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeDatasetVersionsResponse,
        )

    def describe_datasets(self, request, config=None):
        """
        describe_datasets

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeDatasetsResponse data
        :rtype: DescribeDatasetsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeDatasets'
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.storage_type is not None:
            params['storageType'] = request.storage_type
        if request.storage_instances is not None:
            params['storageInstances'] = request.storage_instances
        if request.import_format is not None:
            params['importFormat'] = request.import_format
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeDatasetsResponse,
        )

    def describe_group_service(self, request, config=None):
        """
        describe_group_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeGroupServiceResponse data
        :rtype: DescribeGroupServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeGroupService'
        if request.service_group_id is not None:
            params['serviceGroupId'] = request.service_group_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeGroupServiceResponse,
        )

    def describe_group_service_access(self, request, config=None):
        """
        describe_group_service_access

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeGroupServiceAccessResponse data
        :rtype: DescribeGroupServiceAccessResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeGroupServiceAccess'
        if request.service_group_id is not None:
            params['serviceGroupId'] = request.service_group_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeGroupServiceAccessResponse,
        )

    def describe_group_services(self, request, config=None):
        """
        describe_group_services

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeGroupServicesResponse data
        :rtype: DescribeGroupServicesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeGroupServices'
        if request.description is not None:
            params['description'] = request.description
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeGroupServicesResponse,
        )

    def describe_job(self, request, config=None):
        """
        describe_job

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobResponse data
        :rtype: DescribeJobResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJob'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobResponse,
        )

    def describe_job_events(self, request, config=None):
        """
        describe_job_events

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobEventsResponse data
        :rtype: DescribeJobEventsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobEvents'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobEventsResponse,
        )

    def describe_job_logs(self, request, config=None):
        """
        describe_job_logs

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobLogsResponse data
        :rtype: DescribeJobLogsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobLogs'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobLogsResponse,
        )

    def describe_job_metrics(self, request, config=None):
        """
        describe_job_metrics

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobMetricsResponse data
        :rtype: DescribeJobMetricsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobMetrics'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobMetricsResponse,
        )

    def describe_job_nodes(self, request, config=None):
        """
        describe_job_nodes

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobNodesResponse data
        :rtype: DescribeJobNodesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobNodes'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobNodesResponse,
        )

    def describe_job_webterminal(self, request, config=None):
        """
        describe_job_webterminal

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobWebterminalResponse data
        :rtype: DescribeJobWebterminalResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobWebterminal'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobWebterminalResponse,
        )

    def describe_jobs(self, request, config=None):
        """
        describe_jobs

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeJobsResponse data
        :rtype: DescribeJobsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribeJobs'
        params['resourcePoolId'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeJobsResponse,
        )

    def describe_model(self, request, config=None):
        """
        describe_model

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeModelResponse data
        :rtype: DescribeModelResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeModel'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeModelResponse,
        )

    def describe_model_version(self, request, config=None):
        """
        describe_model_version

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeModelVersionResponse data
        :rtype: DescribeModelVersionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeModelVersion'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        if request.version_id is not None:
            params['versionId'] = request.version_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeModelVersionResponse,
        )

    def describe_model_versions(self, request, config=None):
        """
        describe_model_versions

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeModelVersionsResponse data
        :rtype: DescribeModelVersionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeModelVersions'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeModelVersionsResponse,
        )

    def describe_models(self, request, config=None):
        """
        describe_models

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeModelsResponse data
        :rtype: DescribeModelsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeModels'
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeModelsResponse,
        )

    def describe_pod_events(self, request, config=None):
        """
        describe_pod_events

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribePodEventsResponse data
        :rtype: DescribePodEventsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'DescribePodEvents'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribePodEventsResponse,
        )

    def describe_service(self, request, config=None):
        """
        describe_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceResponse data
        :rtype: DescribeServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeService'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceResponse,
        )

    def describe_service_changelog(self, request, config=None):
        """
        describe_service_changelog

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceChangelogResponse data
        :rtype: DescribeServiceChangelogResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServiceChangelog'
        if request.change_id is not None:
            params['changeId'] = request.change_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceChangelogResponse,
        )

    def describe_service_changelogs(self, request, config=None):
        """
        describe_service_changelogs

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceChangelogsResponse data
        :rtype: DescribeServiceChangelogsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServiceChangelogs'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.change_type is not None:
            params['changeType'] = request.change_type
        if request.order is not None:
            params['order'] = request.order
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceChangelogsResponse,
        )

    def describe_service_logs(self, request, config=None):
        """
        describe_service_logs

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceLogsResponse data
        :rtype: DescribeServiceLogsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServiceLogs'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceLogsResponse,
        )

    def describe_service_pod_groups(self, request, config=None):
        """
        describe_service_pod_groups

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServicePodGroupsResponse data
        :rtype: DescribeServicePodGroupsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServicePodGroups'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServicePodGroupsResponse,
        )

    def describe_service_pods(self, request, config=None):
        """
        describe_service_pods

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServicePodsResponse data
        :rtype: DescribeServicePodsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServicePods'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServicePodsResponse,
        )

    def describe_service_status(self, request, config=None):
        """
        describe_service_status

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceStatusResponse data
        :rtype: DescribeServiceStatusResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServiceStatus'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceStatusResponse,
        )

    def describe_service_webterminal(self, request, config=None):
        """
        describe_service_webterminal

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServiceWebterminalResponse data
        :rtype: DescribeServiceWebterminalResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServiceWebterminal'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServiceWebterminalResponse,
        )

    def describe_services(self, request, config=None):
        """
        describe_services

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeServicesResponse data
        :rtype: DescribeServicesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DescribeServices'
        if request.page_number is not None:
            params['pageNumber'] = request.page_number
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.order_by is not None:
            params['orderBy'] = request.order_by
        if request.order is not None:
            params['order'] = request.order
        if request.keyword is not None:
            params['keyword'] = request.keyword
        if request.description is not None:
            params['description'] = request.description
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DescribeServicesResponse,
        )

    def disable_service_pod(self, request, config=None):
        """
        disable_service_pod

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DisableServicePodResponse data
        :rtype: DisableServicePodResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'DisableServicePod'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.instance_id is not None:
            params['instanceId'] = request.instance_id
        if request.block is not None:
            params['block'] = request.block
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=DisableServicePodResponse,
        )

    def modify_dataset(self, request, config=None):
        """
        modify_dataset

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'ModifyDataset'
        if request.dataset_id is not None:
            params['datasetId'] = request.dataset_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
        )

    def modify_job(self, request, config=None):
        """
        modify_job

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyJobResponse data
        :rtype: ModifyJobResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'ModifyJob'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ModifyJobResponse,
        )

    def modify_model(self, request, config=None):
        """
        modify_model

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'ModifyModel'
        if request.model_id is not None:
            params['modelId'] = request.model_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
        )

    def modify_service(self, request, config=None):
        """
        modify_service

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyServiceResponse data
        :rtype: ModifyServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {b'Accept': b'*/*', b'Content-Type': b'application/json'}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'ModifyService'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.description is not None:
            params['description'] = request.description
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            params=params,
            config=merged_config,
            model=ModifyServiceResponse,
        )

    def modify_service_net_config(self, request, config=None):
        """
        modify_service_net_config

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyServiceNetConfigResponse data
        :rtype: ModifyServiceNetConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'ModifyServiceNetConfig'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.public_access is not None:
            params['publicAccess'] = request.public_access
        if request.eip is not None:
            params['eip'] = request.eip
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=ModifyServiceNetConfigResponse,
        )

    def modify_service_replicas(self, request, config=None):
        """
        modify_service_replicas

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ModifyServiceReplicasResponse data
        :rtype: ModifyServiceReplicasResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = {}
        headers[b'Version'] = b'v2'
        params = {}
        params['action'] = 'ModifyServiceReplicas'
        if request.service_id is not None:
            params['serviceId'] = request.service_id
        if request.instance_count is not None:
            params['instanceCount'] = request.instance_count
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            headers=headers,
            params=params,
            config=merged_config,
            model=ModifyServiceReplicasResponse,
        )

    def stop_job(self, request, config=None):
        """
        stop_job

        :param request: Request entity containing all parameters
        :type request: AihcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StopJobResponse data
        :rtype: StopJobResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        headers = None
        params = {}
        params['action'] = 'StopJob'
        params['resourcePoolId'] = 'xxxx'
        params['queueID'] = 'xxxx'
        if request.resource_pool_id is not None:
            params['resourcePoolId'] = request.resource_pool_id
        if request.queue_id is not None:
            params['queueID'] = request.queue_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=StopJobResponse,
        )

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
