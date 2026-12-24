"""
Example for cfc client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_cfc.models.create_alias_response import CreateAliasResponse
from baiducloud_python_sdk_cfc.models.create_event_source_mapping_response import CreateEventSourceMappingResponse
from baiducloud_python_sdk_cfc.models.create_flow_response import CreateFlowResponse
from baiducloud_python_sdk_cfc.models.create_function_response import CreateFunctionResponse
from baiducloud_python_sdk_cfc.models.create_trigger_response import CreateTriggerResponse
from baiducloud_python_sdk_cfc.models.describe_execution_response import DescribeExecutionResponse
from baiducloud_python_sdk_cfc.models.describe_flow_response import DescribeFlowResponse
from baiducloud_python_sdk_cfc.models.get_alias_response import GetAliasResponse
from baiducloud_python_sdk_cfc.models.get_event_source_mapping_response import GetEventSourceMappingResponse
from baiducloud_python_sdk_cfc.models.get_execution_history_response import GetExecutionHistoryResponse
from baiducloud_python_sdk_cfc.models.get_function_response import GetFunctionResponse
from baiducloud_python_sdk_cfc.models.get_function_configuration_response import GetFunctionConfigurationResponse
from baiducloud_python_sdk_cfc.models.invocations_response import InvocationsResponse
from baiducloud_python_sdk_cfc.models.list_aliases_response import ListAliasesResponse
from baiducloud_python_sdk_cfc.models.list_event_source_mappings_response import ListEventSourceMappingsResponse
from baiducloud_python_sdk_cfc.models.list_executions_response import ListExecutionsResponse
from baiducloud_python_sdk_cfc.models.list_flow_response import ListFlowResponse
from baiducloud_python_sdk_cfc.models.list_functions_response import ListFunctionsResponse
from baiducloud_python_sdk_cfc.models.list_triggers_response import ListTriggersResponse
from baiducloud_python_sdk_cfc.models.list_versions_by_function_response import ListVersionsByFunctionResponse
from baiducloud_python_sdk_cfc.models.publish_version_response import PublishVersionResponse
from baiducloud_python_sdk_cfc.models.set_reserved_concurrency_response import SetReservedConcurrencyResponse
from baiducloud_python_sdk_cfc.models.start_execution_response import StartExecutionResponse
from baiducloud_python_sdk_cfc.models.stop_execution_response import StopExecutionResponse
from baiducloud_python_sdk_cfc.models.update_alias_response import UpdateAliasResponse
from baiducloud_python_sdk_cfc.models.update_event_source_mapping_response import UpdateEventSourceMappingResponse
from baiducloud_python_sdk_cfc.models.update_flow_response import UpdateFlowResponse
from baiducloud_python_sdk_cfc.models.update_function_code_response import UpdateFunctionCodeResponse
from baiducloud_python_sdk_cfc.models.update_function_config_response import UpdateFunctionConfigResponse
from baiducloud_python_sdk_cfc.models.update_trigger_response import UpdateTriggerResponse

_logger = logging.getLogger(__name__)


class CfcClient(BceBaseClient):
    """
    cfc base sdk client
    """

    CONSTANT_V1 = b'v1'

    CONSTANT_EVENT_SOURCE_MAPPINGS = b'event-source-mappings'

    CONSTANT_FLOW = b'flow'

    CONSTANT_FLOWS = b'flows'

    CONSTANT_RELATION = b'relation'

    CONSTANT_FUNCTIONS = b'functions'

    CONSTANT_CONFIGURATION = b'configuration'

    CONSTANT_EXECUTION = b'execution'

    CONSTANT_START = b'start'

    CONSTANT_INVOCATIONS = b'invocations'

    CONSTANT_ALIASES = b'aliases'

    CONSTANT_HISTORY = b'history'

    CONSTANT_CONCURRENCY = b'concurrency'

    CONSTANT_VERSIONS = b'versions'

    CONSTANT_STOP = b'stop'

    CONSTANT_EXECUTIONS = b'executions'

    CONSTANT_CODE = b'code'

    def __init__(self, config=None):
        """
        Initialize the cfc client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def create_alias(self, request, config=None):
        """
        create_alias

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAliasResponse data
        :rtype: CreateAliasResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_ALIASES,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateAliasResponse,
        )

    def create_event_source_mapping(self, request, config=None):
        """
        create_event_source_mapping

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateEventSourceMappingResponse data
        :rtype: CreateEventSourceMappingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EVENT_SOURCE_MAPPINGS)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateEventSourceMappingResponse,
        )

    def create_flow(self, request, config=None):
        """
        create_flow

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateFlowResponse data
        :rtype: CreateFlowResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FLOW)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=CreateFlowResponse
        )

    def create_function(self, request, config=None):
        """
        create_function

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateFunctionResponse data
        :rtype: CreateFunctionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FUNCTIONS)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateFunctionResponse,
        )

    def create_trigger(self, request, config=None):
        """
        create_trigger

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateTriggerResponse data
        :rtype: CreateTriggerResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_RELATION)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateTriggerResponse,
        )

    def delete_alias(self, request, config=None):
        """
        delete_alias

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_ALIASES,
            request.alias_name,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def delete_event_source_mapping(self, request, config=None):
        """
        delete_event_source_mapping

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EVENT_SOURCE_MAPPINGS, request.uuid)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def delete_function(self, request, config=None):
        """
        delete_function

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FUNCTIONS, request.function_name)
        headers = None
        params = {}
        if request.qualifier is not None:
            params['Qualifier'] = request.qualifier
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_reserved_concurrency(self, request, config=None):
        """
        delete_reserved_concurrency

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_CONCURRENCY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, config=merged_config)

    def delete_trigger(self, request, config=None):
        """
        delete_trigger

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_RELATION)
        headers = None
        params = {}
        if request.target is not None:
            params['Target'] = request.target
        if request.source is not None:
            params['Source'] = request.source
        if request.relation_id is not None:
            params['RelationId'] = request.relation_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_workflow(self, request, config=None):
        """
        delete_workflow

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FLOW)
        headers = None
        params = {}
        if request.flow_name is not None:
            params['flowName'] = request.flow_name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def describe_execution(self, request, config=None):
        """
        describe_execution

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeExecutionResponse data
        :rtype: DescribeExecutionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EXECUTION)
        headers = None
        params = {}
        if request.flow_name is not None:
            params['flowName'] = request.flow_name
        if request.execution_name is not None:
            params['executionName'] = request.execution_name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=DescribeExecutionResponse
        )

    def describe_flow(self, request, config=None):
        """
        describe_flow

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeFlowResponse data
        :rtype: DescribeFlowResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FLOW)
        headers = None
        params = {}
        if request.flow_name is not None:
            params['flowName'] = request.flow_name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=DescribeFlowResponse
        )

    def get_alias(self, request, config=None):
        """
        get_alias

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetAliasResponse data
        :rtype: GetAliasResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_ALIASES,
            request.alias_name,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetAliasResponse)

    def get_event_source_mapping(self, request, config=None):
        """
        get_event_source_mapping

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetEventSourceMappingResponse data
        :rtype: GetEventSourceMappingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EVENT_SOURCE_MAPPINGS, request.uuid)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, config=merged_config, model=GetEventSourceMappingResponse
        )

    def get_execution_history(self, request, config=None):
        """
        get_execution_history

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetExecutionHistoryResponse data
        :rtype: GetExecutionHistoryResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EXECUTION, CfcClient.CONSTANT_HISTORY)
        headers = None
        params = {}
        if request.flow_name is not None:
            params['flowName'] = request.flow_name
        if request.execution_name is not None:
            params['executionName'] = request.execution_name
        if request.limit is not None:
            params['limit'] = request.limit
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetExecutionHistoryResponse
        )

    def get_function(self, request, config=None):
        """
        get_function

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetFunctionResponse data
        :rtype: GetFunctionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FUNCTIONS, request.function_name)
        headers = None
        params = {}
        if request.qualifier is not None:
            params['Qualifier'] = request.qualifier
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetFunctionResponse
        )

    def get_function_configuration(self, request, config=None):
        """
        get_function_configuration

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetFunctionConfigurationResponse data
        :rtype: GetFunctionConfigurationResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_CONFIGURATION,
        )
        headers = None
        params = {}
        if request.qualifier is not None:
            params['Qualifier'] = request.qualifier
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetFunctionConfigurationResponse
        )

    def invocations(self, request, config=None):
        """
        invocations

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing InvocationsResponse data
        :rtype: InvocationsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_INVOCATIONS,
        )
        headers = None
        params = {}
        if request.invocation_type is not None:
            params['InvocationType'] = request.invocation_type
        if request.log_type is not None:
            params['LogType'] = request.log_type
        if request.qualifier is not None:
            params['Qualifier'] = request.qualifier
        body_stream = request.body
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=body_stream,
            params=params,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=InvocationsResponse,
        )

    def list_aliases(self, request, config=None):
        """
        list_aliases

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListAliasesResponse data
        :rtype: ListAliasesResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_ALIASES,
        )
        headers = None
        params = {}
        if request.function_version is not None:
            params['FunctionVersion'] = request.function_version
        if request.marker is not None:
            params['Marker'] = request.marker
        if request.max_items is not None:
            params['MaxItems'] = request.max_items
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListAliasesResponse
        )

    def list_event_source_mappings(self, request, config=None):
        """
        list_event_source_mappings

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListEventSourceMappingsResponse data
        :rtype: ListEventSourceMappingsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EVENT_SOURCE_MAPPINGS)
        headers = None
        params = {}
        if request.function_name is not None:
            params['FunctionName'] = request.function_name
        if request.marker is not None:
            params['Marker'] = request.marker
        if request.max_items is not None:
            params['MaxItems'] = request.max_items
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListEventSourceMappingsResponse
        )

    def list_executions(self, request, config=None):
        """
        list_executions

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListExecutionsResponse data
        :rtype: ListExecutionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EXECUTIONS)
        headers = None
        params = {}
        if request.flow_name is not None:
            params['flowName'] = request.flow_name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListExecutionsResponse
        )

    def list_flow(self, config=None):
        """
        list_flow
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListFlowResponse data
        :rtype: ListFlowResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FLOWS)
        headers = None
        return self._send_request(http_methods.GET, path=path, config=config, model=ListFlowResponse)

    def list_functions(self, request, config=None):
        """
        list_functions

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListFunctionsResponse data
        :rtype: ListFunctionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FUNCTIONS)
        headers = None
        params = {}
        if request.function_version is not None:
            params['FunctionVersion'] = request.function_version
        if request.marker is not None:
            params['Marker'] = request.marker
        if request.max_items is not None:
            params['MaxItems'] = request.max_items
        if request.page is not None:
            params['page'] = request.page
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.search_fn is not None:
            params['searchFN'] = request.search_fn
        if request.runtime is not None:
            params['runtime'] = request.runtime
        if request.service_name is not None:
            params['serviceName'] = request.service_name
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListFunctionsResponse
        )

    def list_triggers(self, request, config=None):
        """
        list_triggers

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListTriggersResponse data
        :rtype: ListTriggersResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_RELATION)
        headers = None
        params = {}
        if request.function_brn is not None:
            params['FunctionBrn'] = request.function_brn
        if request.scope_type is not None:
            params['ScopeType'] = request.scope_type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListTriggersResponse
        )

    def list_versions_by_function(self, request, config=None):
        """
        list_versions_by_function

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListVersionsByFunctionResponse data
        :rtype: ListVersionsByFunctionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_VERSIONS,
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['Marker'] = request.marker
        if request.max_items is not None:
            params['MaxItems'] = request.max_items
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListVersionsByFunctionResponse
        )

    def publish_version(self, request, config=None):
        """
        publish_version

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing PublishVersionResponse data
        :rtype: PublishVersionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_VERSIONS,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=PublishVersionResponse,
        )

    def set_reserved_concurrency(self, request, config=None):
        """
        set_reserved_concurrency

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SetReservedConcurrencyResponse data
        :rtype: SetReservedConcurrencyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_CONCURRENCY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=SetReservedConcurrencyResponse,
        )

    def start_execution(self, request, config=None):
        """
        start_execution

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StartExecutionResponse data
        :rtype: StartExecutionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EXECUTION, CfcClient.CONSTANT_START)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=StartExecutionResponse,
        )

    def stop_execution(self, request, config=None):
        """
        stop_execution

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StopExecutionResponse data
        :rtype: StopExecutionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EXECUTION, CfcClient.CONSTANT_STOP)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=StopExecutionResponse,
        )

    def update_alias(self, request, config=None):
        """
        update_alias

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAliasResponse data
        :rtype: UpdateAliasResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_ALIASES,
            request.alias_name,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config, model=UpdateAliasResponse
        )

    def update_event_source_mapping(self, request, config=None):
        """
        update_event_source_mapping

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateEventSourceMappingResponse data
        :rtype: UpdateEventSourceMappingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_EVENT_SOURCE_MAPPINGS, request.uuid)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateEventSourceMappingResponse,
        )

    def update_flow(self, request, config=None):
        """
        update_flow

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateFlowResponse data
        :rtype: UpdateFlowResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FLOW)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), config=merged_config, model=UpdateFlowResponse
        )

    def update_function_code(self, request, config=None):
        """
        update_function_code

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateFunctionCodeResponse data
        :rtype: UpdateFunctionCodeResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_FUNCTIONS, request.function_name, CfcClient.CONSTANT_CODE
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateFunctionCodeResponse,
        )

    def update_function_config(self, request, config=None):
        """
        update_function_config

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateFunctionConfigResponse data
        :rtype: UpdateFunctionConfigResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            CfcClient.CONSTANT_V1,
            CfcClient.CONSTANT_FUNCTIONS,
            request.function_name,
            CfcClient.CONSTANT_CONFIGURATION,
        )
        headers = None
        params = {}
        if request.qualifier is not None:
            params['Qualifier'] = request.qualifier
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=UpdateFunctionConfigResponse,
        )

    def update_trigger(self, request, config=None):
        """
        update_trigger

        :param request: Request entity containing all parameters
        :type request: CfcClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateTriggerResponse data
        :rtype: UpdateTriggerResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CfcClient.CONSTANT_V1, CfcClient.CONSTANT_RELATION)
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateTriggerResponse,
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
