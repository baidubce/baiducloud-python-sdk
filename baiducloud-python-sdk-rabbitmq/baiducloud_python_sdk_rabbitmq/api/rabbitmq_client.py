"""
Example for rabbitmq client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_rabbitmq.models.create_cluster_response import CreateClusterResponse
from baiducloud_python_sdk_rabbitmq.models.delete_cluster_response import DeleteClusterResponse
from baiducloud_python_sdk_rabbitmq.models.get_access_endpoints_by_cluster_id_response import (
    GetAccessEndpointsByClusterIdResponse,
)
from baiducloud_python_sdk_rabbitmq.models.get_cluster_detail_response import GetClusterDetailResponse
from baiducloud_python_sdk_rabbitmq.models.get_nodes_by_cluster_response import GetNodesByClusterResponse
from baiducloud_python_sdk_rabbitmq.models.get_operations_detail_response import GetOperationsDetailResponse
from baiducloud_python_sdk_rabbitmq.models.query_cluster_list_response import QueryClusterListResponse
from baiducloud_python_sdk_rabbitmq.models.query_task_detail_response import QueryTaskDetailResponse
from baiducloud_python_sdk_rabbitmq.models.query_task_list_response import QueryTaskListResponse
from baiducloud_python_sdk_rabbitmq.models.start_cluster_response import StartClusterResponse
from baiducloud_python_sdk_rabbitmq.models.stop_cluster_response import StopClusterResponse
from baiducloud_python_sdk_rabbitmq.models.switch_eip_response import SwitchEipResponse
from baiducloud_python_sdk_rabbitmq.models.update_broker_count_response import UpdateBrokerCountResponse
from baiducloud_python_sdk_rabbitmq.models.update_broker_node_type_response import UpdateBrokerNodeTypeResponse
from baiducloud_python_sdk_rabbitmq.models.update_security_groups_response import UpdateSecurityGroupsResponse
from baiducloud_python_sdk_rabbitmq.models.updatebroker_disk_capacity_response import UpdatebrokerDiskCapacityResponse

_logger = logging.getLogger(__name__)


class RabbitmqClient(BceBaseClient):
    """
    rabbitmq base sdk client
    """

    VERSION_V2 = b'/v2'

    CONSTANT_CLUSTERS = b'clusters'

    CONSTANT_EXPAND_BROKER_DISK_CAPACITY = b'expand-broker-disk-capacity'

    CONSTANT_ACCESS_ENDPOINTS = b'access-endpoints'

    CONSTANT_SECURITY_GROUPS = b'security-groups'

    CONSTANT_ACTIONS = b'actions'

    CONSTANT_START = b'start'

    CONSTANT_INCREASE_BROKER_COUNT = b'increase-broker-count'

    CONSTANT_EIPS = b'eips'

    CONSTANT_SWITCH = b'switch'

    CONSTANT_UPDATE_BROKER_NODE_TYPE = b'update-broker-node-type'

    CONSTANT_OPERATIONS = b'operations'

    CONSTANT_STOP = b'stop'

    CONSTANT_NODES = b'nodes'

    def __init__(self, config=None):
        """
        Initialize the rabbitmq client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def create_cluster(self, request, config=None):
        """
        create_cluster

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateClusterResponse data
        :rtype: CreateClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(RabbitmqClient.VERSION_V2, RabbitmqClient.CONSTANT_CLUSTERS)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateClusterResponse,
        )

    def delete_cluster(self, request, config=None):
        """
        delete_cluster

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteClusterResponse data
        :rtype: DeleteClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(RabbitmqClient.VERSION_V2, RabbitmqClient.CONSTANT_CLUSTERS, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config, model=DeleteClusterResponse)

    def get_access_endpoints_by_cluster_id(self, request, config=None):
        """
        get_access_endpoints_by_cluster_id

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetAccessEndpointsByClusterIdResponse data
        :rtype: GetAccessEndpointsByClusterIdResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_ACCESS_ENDPOINTS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetAccessEndpointsByClusterIdResponse
        )

    def get_cluster_detail(self, request, config=None):
        """
        get_cluster_detail

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetClusterDetailResponse data
        :rtype: GetClusterDetailResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(RabbitmqClient.VERSION_V2, RabbitmqClient.CONSTANT_CLUSTERS, request.cluster_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetClusterDetailResponse)

    def get_nodes_by_cluster(self, request, config=None):
        """
        get_nodes_by_cluster

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetNodesByClusterResponse data
        :rtype: GetNodesByClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_NODES,
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        if request.state is not None:
            params['state'] = request.state
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetNodesByClusterResponse
        )

    def get_operations_detail(self, request, config=None):
        """
        get_operations_detail

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetOperationsDetailResponse data
        :rtype: GetOperationsDetailResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_ACTIONS,
            request.action_id,
            RabbitmqClient.CONSTANT_OPERATIONS,
            request.operation_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetOperationsDetailResponse)

    def query_cluster_list(self, request, config=None):
        """
        query_cluster_list

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryClusterListResponse data
        :rtype: QueryClusterListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(RabbitmqClient.VERSION_V2, RabbitmqClient.CONSTANT_CLUSTERS)
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        if request.cluster_name is not None:
            params['clusterName'] = request.cluster_name
        if request.state is not None:
            params['state'] = request.state
        if request.mode is not None:
            params['mode'] = request.mode
        if request.rabbitmq_version is not None:
            params['rabbitmqVersion'] = request.rabbitmq_version
        if request.payment is not None:
            params['payment'] = request.payment
        if request.tag_key is not None:
            params['tagKey'] = request.tag_key
        if request.tag_value is not None:
            params['tagValue'] = request.tag_value
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryClusterListResponse
        )

    def query_task_detail(self, request, config=None):
        """
        query_task_detail

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTaskDetailResponse data
        :rtype: QueryTaskDetailResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_ACTIONS,
            request.action_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=QueryTaskDetailResponse)

    def query_task_list(self, request, config=None):
        """
        query_task_list

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTaskListResponse data
        :rtype: QueryTaskListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_ACTIONS,
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        if request.name is not None:
            params['name'] = request.name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryTaskListResponse
        )

    def start_cluster(self, request, config=None):
        """
        start_cluster

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StartClusterResponse data
        :rtype: StartClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_START,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, config=merged_config, model=StartClusterResponse)

    def stop_cluster(self, request, config=None):
        """
        stop_cluster

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StopClusterResponse data
        :rtype: StopClusterResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_STOP,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, config=merged_config, model=StopClusterResponse)

    def switch_eip(self, request, config=None):
        """
        switch_eip

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SwitchEipResponse data
        :rtype: SwitchEipResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_EIPS,
            RabbitmqClient.CONSTANT_SWITCH,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config, model=SwitchEipResponse
        )

    def update_broker_count(self, request, config=None):
        """
        update_broker_count

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateBrokerCountResponse data
        :rtype: UpdateBrokerCountResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_INCREASE_BROKER_COUNT,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateBrokerCountResponse,
        )

    def update_broker_node_type(self, request, config=None):
        """
        update_broker_node_type

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateBrokerNodeTypeResponse data
        :rtype: UpdateBrokerNodeTypeResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_UPDATE_BROKER_NODE_TYPE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateBrokerNodeTypeResponse,
        )

    def update_security_groups(self, request, config=None):
        """
        update_security_groups

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateSecurityGroupsResponse data
        :rtype: UpdateSecurityGroupsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_SECURITY_GROUPS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateSecurityGroupsResponse,
        )

    def updatebroker_disk_capacity(self, request, config=None):
        """
        updatebroker_disk_capacity

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdatebrokerDiskCapacityResponse data
        :rtype: UpdatebrokerDiskCapacityResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_EXPAND_BROKER_DISK_CAPACITY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdatebrokerDiskCapacityResponse,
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
