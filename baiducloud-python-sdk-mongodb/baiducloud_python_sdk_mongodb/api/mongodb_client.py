"""
Example for mongodb client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_mongodb.models.add_read_only_nodes_to_replica_set_instances_response import (
    AddReadOnlyNodesToReplicaSetInstancesResponse,
)
from baiducloud_python_sdk_mongodb.models.add_shard_set_instance_component_response import (
    AddShardSetInstanceComponentResponse,
)
from baiducloud_python_sdk_mongodb.models.check_the_whitelist_response import CheckTheWhitelistResponse
from baiducloud_python_sdk_mongodb.models.create_a_replica_set_instance_response import (
    CreateAReplicaSetInstanceResponse,
)
from baiducloud_python_sdk_mongodb.models.create_backup_response import CreateBackupResponse
from baiducloud_python_sdk_mongodb.models.create_shard_set_instance_response import CreateShardSetInstanceResponse
from baiducloud_python_sdk_mongodb.models.create_whitelist_grouping_response import CreateWhitelistGroupingResponse
from baiducloud_python_sdk_mongodb.models.delete_whitelist_grouping_response import DeleteWhitelistGroupingResponse
from baiducloud_python_sdk_mongodb.models.get_read_only_node_list_response import GetReadOnlyNodeListResponse
from baiducloud_python_sdk_mongodb.models.minor_version_upgrade_response import MinorVersionUpgradeResponse
from baiducloud_python_sdk_mongodb.models.obtain_recoverable_time_intervals_response import (
    ObtainRecoverableTimeIntervalsResponse,
)
from baiducloud_python_sdk_mongodb.models.query_audit_log_records_response import QueryAuditLogRecordsResponse
from baiducloud_python_sdk_mongodb.models.query_backup_details_response import QueryBackupDetailsResponse
from baiducloud_python_sdk_mongodb.models.query_backup_list_response import QueryBackupListResponse
from baiducloud_python_sdk_mongodb.models.query_backup_strategy_response import QueryBackupStrategyResponse
from baiducloud_python_sdk_mongodb.models.query_error_logs_response import QueryErrorLogsResponse
from baiducloud_python_sdk_mongodb.models.query_instance_details_response import QueryInstanceDetailsResponse
from baiducloud_python_sdk_mongodb.models.query_instance_list_response import QueryInstanceListResponse
from baiducloud_python_sdk_mongodb.models.query_parameter_template_application_records_response import (
    QueryParameterTemplateApplicationRecordsResponse,
)
from baiducloud_python_sdk_mongodb.models.query_parameter_template_details_response import (
    QueryParameterTemplateDetailsResponse,
)
from baiducloud_python_sdk_mongodb.models.query_parameter_template_list_response import (
    QueryParameterTemplateListResponse,
)
from baiducloud_python_sdk_mongodb.models.query_region_response import QueryRegionResponse
from baiducloud_python_sdk_mongodb.models.query_the_list_of_running_logs_response import (
    QueryTheListOfRunningLogsResponse,
)
from baiducloud_python_sdk_mongodb.models.query_the_security_group_list_in_the_whitelist_response import (
    QueryTheSecurityGroupListInTheWhitelistResponse,
)
from baiducloud_python_sdk_mongodb.models.query_the_whitelist_grouping_list_response import (
    QueryTheWhitelistGroupingListResponse,
)
from baiducloud_python_sdk_mongodb.models.update_whitelist_grouping_response import UpdateWhitelistGroupingResponse
from baiducloud_python_sdk_mongodb.models.view_user_database_list_response import ViewUserDatabaseListResponse
from baiducloud_python_sdk_mongodb.models.view_user_list_response import ViewUserListResponse

_logger = logging.getLogger(__name__)


class MongodbClient(BceBaseClient):
    """
    mongodb base sdk client
    """

    VERSION_V1 = b'/v1'

    CONSTANT_INSTANCE = b'instance'

    CONSTANT_NODE = b'node'

    CONSTANT_V1 = b'v1'

    CONSTANT_BACKUP = b'backup'

    CONSTANT_QUERY_ERROR_LOG_RECORDS = b'queryErrorLogRecords'

    CONSTANT_FLAVOR = b'flavor'

    CONSTANT_AVAILABLE_REGION_LIST = b'availableRegionList'

    CONSTANT_BACKUP_POLICY = b'backupPolicy'

    CONSTANT_PARAMETER_TEMPLATE = b'parameterTemplate'

    CONSTANT_M__O_T_N_F_I_S = b'm-OTNFIS'

    CONSTANT_LIST_SECURITY_GROUPS_IN_WHITELIST = b'listSecurityGroupsInWhitelist'

    CONSTANT_AUDIT_LOGS = b'auditLogs'

    CONSTANT_TAGS = b'tags'

    CONSTANT_API = b'api'

    CONSTANT_MONGO = b'mongo'

    CONSTANT_SECURITY_IP_GROUP = b'securityIpGroup'

    CONSTANT_RECOVER = b'recover'

    CONSTANT_APPLY_RECORD = b'applyRecord'

    CONSTANT_DELETE_PERMANENT = b'deletePermanent'

    CONSTANT_ALLOCATE_NODE_PRIVATE_ACCESS = b'allocateNodePrivateAccess'

    CONSTANT_GET_READONLY_NODES = b'getReadonlyNodes'

    CONSTANT_LIST = b'list'

    CONSTANT_LOG = b'log'

    def __init__(self, config=None):
        """
        Initialize the mongodb client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def add_read_only_nodes_to_replica_set_instances(self, request, config=None):
        """
        add_read_only_nodes_to_replica_set_instances

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing AddReadOnlyNodesToReplicaSetInstancesResponse data
        :rtype: AddReadOnlyNodesToReplicaSetInstancesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['resize'] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=AddReadOnlyNodesToReplicaSetInstancesResponse,
        )

    def add_shard_set_instance_component(self, request, config=None):
        """
        add_shard_set_instance_component

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing AddShardSetInstanceComponentResponse data
        :rtype: AddShardSetInstanceComponentResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_NODE,
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=AddShardSetInstanceComponentResponse,
        )

    def apply_for_internal_network_access_to_shard_and_config_server_components(self, request, config=None):
        """
        apply_for_internal_network_access_to_shard_and_config_server_components

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_ALLOCATE_NODE_PRIVATE_ACCESS,
        )
        headers = None
        params = {}
        params['allocateNodePrivateAccess'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def apply_parameter_templates_to_instances(self, request, config=None):
        """
        apply_parameter_templates_to_instances

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['applyParameterTemplate'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def billing_service_suspension(self, request, config=None):
        """
        billing_service_suspension

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', request.version, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['stopService'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def bind_unbind_tags(self, request, config=None):
        """
        bind_unbind_tags

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_TAGS)
        headers = None
        params = {}
        if request.action is not None:
            params['action'] = request.action
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def change_account_password(self, request, config=None):
        """
        change_account_password

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['resetPassword'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def change_backup_notes(self, request, config=None):
        """
        change_backup_notes

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP,
            request.backup_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config)

    def change_backup_strategy(self, request, config=None):
        """
        change_backup_strategy

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP_POLICY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config)

    def change_instance_name(self, request, config=None):
        """
        change_instance_name

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['modifyName'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def change_shard_instance_configuration(self, request, config=None):
        """
        change_shard_instance_configuration

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_NODE,
            request.node_id,
        )
        headers = None
        params = {}
        params['resize'] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def change_the_instance_component_name_of_the_shard_set(self, request, config=None):
        """
        change_the_instance_component_name_of_the_shard_set

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_NODE,
            request.node_id,
        )
        headers = None
        params = {}
        params['modifyName'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def change_the_instance_configuration_of_the_replica_set(self, request, config=None):
        """
        change_the_instance_configuration_of_the_replica_set

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['resize'] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def check_the_whitelist(self, request, config=None):
        """
        check_the_whitelist

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CheckTheWhitelistResponse data
        :rtype: CheckTheWhitelistResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['describeSecurityIps'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=CheckTheWhitelistResponse
        )

    def create_a_replica_set_instance(self, request, config=None):
        """
        create_a_replica_set_instance

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAReplicaSetInstanceResponse data
        :rtype: CreateAReplicaSetInstanceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateAReplicaSetInstanceResponse,
        )

    def create_backup(self, request, config=None):
        """
        create_backup

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateBackupResponse data
        :rtype: CreateBackupResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateBackupResponse,
        )

    def create_custom_parameter_template(self, request, config=None):
        """
        create_custom_parameter_template

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_PARAMETER_TEMPLATE
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, body=request.to_json_string(), config=merged_config)

    def create_shard_set_instance(self, request, config=None):
        """
        create_shard_set_instance

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateShardSetInstanceResponse data
        :rtype: CreateShardSetInstanceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateShardSetInstanceResponse,
        )

    def create_user(self, request, config=None):
        """
        create_user

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['createUser'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def create_user_database(self, request, config=None):
        """
        create_user_database

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['createDatabase'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def create_whitelist_grouping(self, request, config=None):
        """
        create_whitelist_grouping

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateWhitelistGroupingResponse data
        :rtype: CreateWhitelistGroupingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_API,
            MongodbClient.CONSTANT_MONGO,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_SECURITY_IP_GROUP,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateWhitelistGroupingResponse,
        )

    def delete_backup(self, request, config=None):
        """
        delete_backup

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP,
            request.backup_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def delete_custom_parameter_template(self, request, config=None):
        """
        delete_custom_parameter_template

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_PARAMETER_TEMPLATE,
            request.template_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def delete_user(self, request, config=None):
        """
        delete_user

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['dropUser'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def delete_user_database(self, request, config=None):
        """
        delete_user_database

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['dropDatabase'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def delete_whitelist_grouping(self, request, config=None):
        """
        delete_whitelist_grouping

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteWhitelistGroupingResponse data
        :rtype: DeleteWhitelistGroupingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_API,
            MongodbClient.CONSTANT_MONGO,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_SECURITY_IP_GROUP,
            request.uuid,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.DELETE, path=path, config=merged_config, model=DeleteWhitelistGroupingResponse
        )

    def enable_audit_log_service(self, request, config=None):
        """
        enable_audit_log_service

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['startLogging'] = None
        if request.type is not None:
            params['type'] = request.type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def get_read_only_node_list(self, request, config=None):
        """
        get_read_only_node_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetReadOnlyNodeListResponse data
        :rtype: GetReadOnlyNodeListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            request.version,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_GET_READONLY_NODES,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetReadOnlyNodeListResponse)

    def master_slave_switching_of_replica_set_instances(self, request, config=None):
        """
        master_slave_switching_of_replica_set_instances

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['switchHA'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def master_slave_switching_of_shard_instance_components(self, request, config=None):
        """
        master_slave_switching_of_shard_instance_components

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_NODE,
            request.node_id,
        )
        headers = None
        params = {}
        params['switchHA'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def migration_of_availability_zone(self, request, config=None):
        """
        migration_of_availability_zone

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['migrateAzone'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def minor_version_upgrade(self, request, config=None):
        """
        minor_version_upgrade

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing MinorVersionUpgradeResponse data
        :rtype: MinorVersionUpgradeResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['upgradeMinorEngineVersion'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=MinorVersionUpgradeResponse,
        )

    def modify_security_group_bind_or_unbind(self, request, config=None):
        """
        modify_security_group_bind_or_unbind

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['modifySecurityGroup'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def obtain_recoverable_time_intervals(self, request, config=None):
        """
        obtain_recoverable_time_intervals

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ObtainRecoverableTimeIntervalsResponse data
        :rtype: ObtainRecoverableTimeIntervalsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['getRecovableTimeRange'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            model=ObtainRecoverableTimeIntervalsResponse,
        )

    def open_operation_log(self, request, config=None):
        """
        open_operation_log

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['startLogging'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def put_a_single_instance_into_the_recycle_bin(self, request, config=None):
        """
        put_a_single_instance_into_the_recycle_bin

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def put_multiple_instances_into_the_recycle_bin(self, request, config=None):
        """
        put_multiple_instances_into_the_recycle_bin

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        if request.db_instance_ids is not None:
            params['dbInstanceIds'] = request.db_instance_ids
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def query_audit_log_records(self, request, config=None):
        """
        query_audit_log_records

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryAuditLogRecordsResponse data
        :rtype: QueryAuditLogRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_AUDIT_LOGS,
        )
        headers = None
        params = {}
        if request.start_time is not None:
            params['startTime'] = request.start_time
        if request.end_time is not None:
            params['endTime'] = request.end_time
        if request.limit is not None:
            params['limit'] = request.limit
        if request.op_type is not None:
            params['opType'] = request.op_type
        if request.database is not None:
            params['database'] = request.database
        if request.collection is not None:
            params['collection'] = request.collection
        if request.user is not None:
            params['user'] = request.user
        if request.remote_ip is not None:
            params['remoteIp'] = request.remote_ip
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryAuditLogRecordsResponse
        )

    def query_backup_details(self, request, config=None):
        """
        query_backup_details

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryBackupDetailsResponse data
        :rtype: QueryBackupDetailsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP,
            request.backup_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=QueryBackupDetailsResponse)

    def query_backup_list(self, request, config=None):
        """
        query_backup_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryBackupListResponse data
        :rtype: QueryBackupListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP,
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryBackupListResponse
        )

    def query_backup_strategy(self, request, config=None):
        """
        query_backup_strategy

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryBackupStrategyResponse data
        :rtype: QueryBackupStrategyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_BACKUP_POLICY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=QueryBackupStrategyResponse)

    def query_error_logs(self, request, config=None):
        """
        query_error_logs

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryErrorLogsResponse data
        :rtype: QueryErrorLogsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_QUERY_ERROR_LOG_RECORDS,
        )
        headers = None
        params = {}
        params['queryErrorLogRecords'] = None
        if request.query_error_log_records is not None:
            params['queryErrorLogRecords'] = request.query_error_log_records
        if request.member_id is not None:
            params['memberId'] = request.member_id
        if request.start_time is not None:
            params['startTime'] = request.start_time
        if request.end_time is not None:
            params['endTime'] = request.end_time
        if request.limit is not None:
            params['limit'] = request.limit
        if request.marker is not None:
            params['marker'] = request.marker
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryErrorLogsResponse
        )

    def query_instance_details(self, request, config=None):
        """
        query_instance_details

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryInstanceDetailsResponse data
        :rtype: QueryInstanceDetailsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=QueryInstanceDetailsResponse
        )

    def query_instance_list(self, request, config=None):
        """
        query_instance_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryInstanceListResponse data
        :rtype: QueryInstanceListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        if request.engine_version is not None:
            params['engineVersion'] = request.engine_version
        if request.storage_engine is not None:
            params['storageEngine'] = request.storage_engine
        if request.db_instance_type is not None:
            params['dbInstanceType'] = request.db_instance_type
        if request.ip is not None:
            params['ip'] = request.ip
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryInstanceListResponse
        )

    def query_parameter_template_application_records(self, request, config=None):
        """
        query_parameter_template_application_records

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryParameterTemplateApplicationRecordsResponse data
        :rtype: QueryParameterTemplateApplicationRecordsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_PARAMETER_TEMPLATE,
            request.template_id,
            MongodbClient.CONSTANT_APPLY_RECORD,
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
            model=QueryParameterTemplateApplicationRecordsResponse,
        )

    def query_parameter_template_details(self, request, config=None):
        """
        query_parameter_template_details

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryParameterTemplateDetailsResponse data
        :rtype: QueryParameterTemplateDetailsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_PARAMETER_TEMPLATE,
            request.template_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=QueryParameterTemplateDetailsResponse
        )

    def query_parameter_template_list(self, request, config=None):
        """
        query_parameter_template_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryParameterTemplateListResponse data
        :rtype: QueryParameterTemplateListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_PARAMETER_TEMPLATE,
            MongodbClient.CONSTANT_LIST,
        )
        headers = None
        params = {}
        if request.type is not None:
            params['type'] = request.type
        if request.cluster_type is not None:
            params['clusterType'] = request.cluster_type
        if request.engine_version is not None:
            params['engineVersion'] = request.engine_version
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryParameterTemplateListResponse
        )

    def query_region(self, config=None):
        """
        query_region
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryRegionResponse data
        :rtype: QueryRegionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_FLAVOR,
            MongodbClient.CONSTANT_AVAILABLE_REGION_LIST,
        )
        headers = None
        return self._send_request(
            http_methods.GET, path=path, config=config, body_parser=QueryRegionResponse._parse_body,
            model=QueryRegionResponse,
        )

    def query_the_list_of_running_logs(self, request, config=None):
        """
        query_the_list_of_running_logs

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTheListOfRunningLogsResponse data
        :rtype: QueryTheListOfRunningLogsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_LOG,
        )
        headers = None
        params = {}
        params['listLogFiles'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=QueryTheListOfRunningLogsResponse
        )

    def query_the_security_group_list_in_the_whitelist(self, request, config=None):
        """
        query_the_security_group_list_in_the_whitelist

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTheSecurityGroupListInTheWhitelistResponse data
        :rtype: QueryTheSecurityGroupListInTheWhitelistResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_LIST_SECURITY_GROUPS_IN_WHITELIST,
        )
        headers = None
        params = {}
        params['listSecurityGroupsInWhitelist'] = None
        if request.list_security_groups_in_whitelist is not None:
            params['listSecurityGroupsInWhitelist'] = request.list_security_groups_in_whitelist
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET,
            path=path,
            params=params,
            config=merged_config,
            model=QueryTheSecurityGroupListInTheWhitelistResponse,
        )

    def query_the_whitelist_grouping_list(self, request, config=None):
        """
        query_the_whitelist_grouping_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryTheWhitelistGroupingListResponse data
        :rtype: QueryTheWhitelistGroupingListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_API,
            MongodbClient.CONSTANT_MONGO,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_SECURITY_IP_GROUP,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=QueryTheWhitelistGroupingListResponse
        )

    def remove_from_recycle_bin(self, request, config=None):
        """
        remove_from_recycle_bin

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_DELETE_PERMANENT
        )
        headers = None
        params = {}
        if request.db_instance_ids is not None:
            params['dbInstanceIds'] = request.db_instance_ids
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, params=params, config=merged_config)

    def remove_from_whitelist(self, request, config=None):
        """
        remove_from_whitelist

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['deleteSecurityIps'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def restart_a_single_instance(self, request, config=None):
        """
        restart_a_single_instance

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['restart'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def restart_multiple_instances(self, request, config=None):
        """
        restart_multiple_instances

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        params['restart'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def restart_the_shard_instance_component(self, request, config=None):
        """
        restart_the_shard_instance_component

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            request.db_instance_id,
            MongodbClient.CONSTANT_NODE,
            request.node_id,
        )
        headers = None
        params = {}
        params['restart'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def restore_from_recycle_bin(self, request, config=None):
        """
        restore_from_recycle_bin

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_RECOVER
        )
        headers = None
        params = {}
        if request.db_instance_ids is not None:
            params['dbInstanceIds'] = request.db_instance_ids
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.POST, path=path, params=params, config=merged_config)

    def restore_the_database_table_to_a_new_instance(self, request, config=None):
        """
        restore_the_database_table_to_a_new_instance

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE)
        headers = None
        params = {}
        params['from'] = 'api'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def restore_the_database_table_to_the_original_instance(self, config=None):
        """
        restore_the_database_table_to_the_original_instance
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_M__O_T_N_F_I_S
        )
        headers = None
        params = {}
        params['restoreToSrc'] = None
        return self._send_request(http_methods.PUT, path=path, params=params, config=config)

    def shut_down_the_audit_log_service(self, request, config=None):
        """
        shut_down_the_audit_log_service

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', MongodbClient.CONSTANT_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['stopLogging'] = None
        if request.type is not None:
            params['type'] = request.type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def start_service_after_billing_shutdown(self, request, config=None):
        """
        start_service_after_billing_shutdown

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', request.version, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['startService'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def update_custom_parameter_template(self, request, config=None):
        """
        update_custom_parameter_template

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            MongodbClient.VERSION_V1,
            MongodbClient.CONSTANT_INSTANCE,
            MongodbClient.CONSTANT_PARAMETER_TEMPLATE,
            request.template_id,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config)

    def update_tag_binding_relationship(self, request, config=None):
        """
        update_tag_binding_relationship

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, MongodbClient.CONSTANT_TAGS)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config)

    def update_user_permissions(self, request, config=None):
        """
        update_user_permissions

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['updateRole'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def update_whitelist_grouping(self, request, config=None):
        """
        update_whitelist_grouping

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateWhitelistGroupingResponse data
        :rtype: UpdateWhitelistGroupingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            MongodbClient.CONSTANT_V1,
            MongodbClient.CONSTANT_API,
            MongodbClient.CONSTANT_MONGO,
            MongodbClient.CONSTANT_INSTANCE,
            request.instance_id,
            MongodbClient.CONSTANT_SECURITY_IP_GROUP,
            request.uuid,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateWhitelistGroupingResponse,
        )

    def view_user_database_list(self, request, config=None):
        """
        view_user_database_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ViewUserDatabaseListResponse data
        :rtype: ViewUserDatabaseListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['listDatabases'] = None
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ViewUserDatabaseListResponse
        )

    def view_user_list(self, request, config=None):
        """
        view_user_list

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ViewUserListResponse data
        :rtype: ViewUserListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.instance_id)
        headers = None
        params = {}
        params['listUsers'] = None
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ViewUserListResponse
        )

    def whitelist_addition(self, request, config=None):
        """
        whitelist_addition

        :param request: Request entity containing all parameters
        :type request: MongodbClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(MongodbClient.VERSION_V1, MongodbClient.CONSTANT_INSTANCE, request.db_instance_id)
        headers = None
        params = {}
        params['addSecurityIps'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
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
