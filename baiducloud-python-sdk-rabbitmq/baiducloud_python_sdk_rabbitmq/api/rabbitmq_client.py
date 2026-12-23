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
from baiducloud_python_sdk_rabbitmq.models.expand_broker_disk_capacity_response import ExpandBrokerDiskCapacityResponse
from baiducloud_python_sdk_rabbitmq.models.get_action_response import GetActionResponse
from baiducloud_python_sdk_rabbitmq.models.get_cluster_access_endpoints_response import (
    GetClusterAccessEndpointsResponse,
)
from baiducloud_python_sdk_rabbitmq.models.get_cluster_detail_response import GetClusterDetailResponse
from baiducloud_python_sdk_rabbitmq.models.get_cluster_nodes_response import GetClusterNodesResponse
from baiducloud_python_sdk_rabbitmq.models.get_operation_response import GetOperationResponse
from baiducloud_python_sdk_rabbitmq.models.increase_broker_count_response import IncreaseBrokerCountResponse
from baiducloud_python_sdk_rabbitmq.models.list_actions_response import ListActionsResponse
from baiducloud_python_sdk_rabbitmq.models.list_clusters_response import ListClustersResponse
from baiducloud_python_sdk_rabbitmq.models.start_cluster_response import StartClusterResponse
from baiducloud_python_sdk_rabbitmq.models.stop_cluster_response import StopClusterResponse
from baiducloud_python_sdk_rabbitmq.models.switch_cluster_public_access_response import (
    SwitchClusterPublicAccessResponse,
)
from baiducloud_python_sdk_rabbitmq.models.update_broker_node_type_response import UpdateBrokerNodeTypeResponse
from baiducloud_python_sdk_rabbitmq.models.update_security_groups_response import UpdateSecurityGroupsResponse

_logger = logging.getLogger(__name__)


class RabbitmqClient(BceBaseClient):
    """
    rabbitmq base sdk client
    """

    VERSION_V2 = b'/v2'

    CONSTANT_CLUSTERS = b'clusters'

    CONSTANT_ACTIONS = b'actions'

    CONSTANT_SECURITY_GROUPS = b'security-groups'

    CONSTANT_EXPAND_BROKER_DISK_CAPACITY = b'expand-broker-disk-capacity'

    CONSTANT_INCREASE_BROKER_COUNT = b'increase-broker-count'

    CONSTANT_START = b'start'

    CONSTANT_ACCESS_ENDPOINTS = b'access-endpoints'

    CONSTANT_NODES = b'nodes'

    CONSTANT_UPDATE_BROKER_NODE_TYPE = b'update-broker-node-type'

    CONSTANT_PUBLIC_ACCESS = b'public-access'

    CONSTANT_SWITCH = b'switch'

    CONSTANT_OPERATIONS = b'operations'

    CONSTANT_STOP = b'stop'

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

    def expand_broker_disk_capacity(self, request, config=None):
        """
        expand_broker_disk_capacity

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ExpandBrokerDiskCapacityResponse data
        :rtype: ExpandBrokerDiskCapacityResponse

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
            model=ExpandBrokerDiskCapacityResponse,
        )

    def get_action(self, request, config=None):
        """
        get_action

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetActionResponse data
        :rtype: GetActionResponse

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
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetActionResponse)

    def get_cluster_access_endpoints(self, request, config=None):
        """
        get_cluster_access_endpoints

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetClusterAccessEndpointsResponse data
        :rtype: GetClusterAccessEndpointsResponse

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
            http_methods.GET, path=path, config=merged_config, model=GetClusterAccessEndpointsResponse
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

    def get_cluster_nodes(self, request, config=None):
        """
        get_cluster_nodes

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetClusterNodesResponse data
        :rtype: GetClusterNodesResponse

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
            http_methods.GET, path=path, params=params, config=merged_config, model=GetClusterNodesResponse
        )

    def get_operation(self, request, config=None):
        """
        get_operation

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetOperationResponse data
        :rtype: GetOperationResponse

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
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetOperationResponse)

    def increase_broker_count(self, request, config=None):
        """
        increase_broker_count

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing IncreaseBrokerCountResponse data
        :rtype: IncreaseBrokerCountResponse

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
            model=IncreaseBrokerCountResponse,
        )

    def list_actions(self, request, config=None):
        """
        list_actions

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListActionsResponse data
        :rtype: ListActionsResponse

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
            http_methods.GET, path=path, params=params, config=merged_config, model=ListActionsResponse
        )

    def list_clusters(self, request, config=None):
        """
        list_clusters

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListClustersResponse data
        :rtype: ListClustersResponse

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
            http_methods.GET, path=path, params=params, config=merged_config, model=ListClustersResponse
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

    def switch_cluster_public_access(self, request, config=None):
        """
        switch_cluster_public_access

        :param request: Request entity containing all parameters
        :type request: RabbitmqClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SwitchClusterPublicAccessResponse data
        :rtype: SwitchClusterPublicAccessResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            RabbitmqClient.VERSION_V2,
            RabbitmqClient.CONSTANT_CLUSTERS,
            request.cluster_id,
            RabbitmqClient.CONSTANT_PUBLIC_ACCESS,
            RabbitmqClient.CONSTANT_SWITCH,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=SwitchClusterPublicAccessResponse,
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
