"""
Example for agentworks client.
"""

import copy
import io
import json
import logging
import mimetypes
import uuid

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.bce_response import BceStreamResponse
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_agentworks.models.cancel_turn_response import CancelTurnResponse
from baiducloud_python_sdk_agentworks.models.check_model_connectivity_response import CheckModelConnectivityResponse
from baiducloud_python_sdk_agentworks.models.create_agent_response import CreateAgentResponse
from baiducloud_python_sdk_agentworks.models.create_mcp_response import CreateMcpResponse
from baiducloud_python_sdk_agentworks.models.create_model_service_response import CreateModelServiceResponse
from baiducloud_python_sdk_agentworks.models.create_session_response import CreateSessionResponse
from baiducloud_python_sdk_agentworks.models.delete_agent_response import DeleteAgentResponse
from baiducloud_python_sdk_agentworks.models.delete_conversation_response import DeleteConversationResponse
from baiducloud_python_sdk_agentworks.models.delete_file_response import DeleteFileResponse
from baiducloud_python_sdk_agentworks.models.delete_mcp_response import DeleteMcpResponse
from baiducloud_python_sdk_agentworks.models.delete_model_service_response import DeleteModelServiceResponse
from baiducloud_python_sdk_agentworks.models.query_a_single_chat_record_response import QueryASingleChatRecordResponse
from baiducloud_python_sdk_agentworks.models.query_a_single_session_response import QueryASingleSessionResponse
from baiducloud_python_sdk_agentworks.models.query_agent_details_response import QueryAgentDetailsResponse
from baiducloud_python_sdk_agentworks.models.query_agent_list_response import QueryAgentListResponse
from baiducloud_python_sdk_agentworks.models.query_chat_history_list_response import QueryChatHistoryListResponse
from baiducloud_python_sdk_agentworks.models.query_file_list_response import QueryFileListResponse
from baiducloud_python_sdk_agentworks.models.query_mcp_details_response import QueryMcpDetailsResponse
from baiducloud_python_sdk_agentworks.models.query_mcp_list_response import QueryMcpListResponse
from baiducloud_python_sdk_agentworks.models.query_mcp_tool_list_response import QueryMcpToolListResponse
from baiducloud_python_sdk_agentworks.models.query_model_list_response import QueryModelListResponse
from baiducloud_python_sdk_agentworks.models.query_session_list_response import QuerySessionListResponse
from baiducloud_python_sdk_agentworks.models.subscribe_session_events_response import SubscribeSessionEventsResponse
from baiducloud_python_sdk_agentworks.models.synchronize_message_sending_response import (
    SynchronizeMessageSendingResponse,
)
from baiducloud_python_sdk_agentworks.models.update_agent_response import UpdateAgentResponse
from baiducloud_python_sdk_agentworks.models.update_mcp_response import UpdateMcpResponse
from baiducloud_python_sdk_agentworks.models.update_model_service_response import UpdateModelServiceResponse
from baiducloud_python_sdk_agentworks.models.upload_file_response import UploadFileResponse

_logger = logging.getLogger(__name__)


def _parse_json_result_envelope(http_response, response):
    """agentworks 成功响应统一包裹为 {"result": {...}, "requestId": "..."}，
    在模块内解包后再交给 response.from_dict；不改公共 core handler，避免影响其他产品。
    """
    body = http_response.read()
    if body:
        from baiducloud_python_sdk_core import compat
        body = compat.convert_to_string(body)
        obj = json.loads(body)
        if isinstance(obj, dict):
            keys = set(obj.keys())
            if keys == {'result', 'requestId'} or keys == {'result'}:
                inner = obj.get('result')
                if isinstance(inner, dict):
                    obj = inner
            response.from_dict(obj)
    http_response.close()
    return True


class AgentworksClient(BceBaseClient):
    """
    agentworks base sdk client
    """

    DEFAULT_ENDPOINT = 'aw-harness.bj.baidubce.com'

    HEADER_ACTOR_ID = b'X-Agentworks-Actor-Id'

    CONSTANT_V1 = b'v1'

    CONSTANT_AGENTS = b'agents'

    CONSTANT_MCPS = b'mcps'

    CONSTANT_UPDATE = b'update'

    CONSTANT_SESSIONS = b'sessions'

    CONSTANT_TURN = b'turn'

    CONSTANT_CANCEL = b'cancel'

    CONSTANT_MESSAGES = b'messages'

    CONSTANT_GET = b'get'

    CONSTANT_CHECK_MODEL_CONNECTIVITY = b'checkModelConnectivity'

    CONSTANT_LIST = b'list'

    CONSTANT_CREATE = b'create'

    CONSTANT_EVENTS = b'events'

    CONSTANT_DELETE_MODEL_SERVICE = b'deleteModelService'

    CONSTANT_MESSAGE = b'message'

    CONSTANT_CREATE_MODEL_SERVICE = b'createModelService'

    CONSTANT_FILES = b'files'

    CONSTANT_DELETE = b'delete'

    CONSTANT_UPLOAD = b'upload'

    CONSTANT_DOWNLOAD = b'download'

    CONSTANT_UPDATE_MODEL_SERVICE = b'updateModelService'

    CONSTANT_TOOLS = b'tools'

    CONSTANT_MODELS = b'models'

    def __init__(self, config=None):
        """
        Initialize the agentworks client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        if config is None:
            from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
            config = BceClientConfiguration()
        if config.endpoint is None:
            config.endpoint = self.DEFAULT_ENDPOINT.encode('utf-8')
        bce_base_client.BceBaseClient.__init__(self, config)
        self._actor_id = None

    def set_actor_id(self, actor_id):
        """
        设置代操作员工标识。设置后除仅管理员可调用的管理接口外，请求都会带
        X-Agentworks-Actor-Id。传 None/空串表示以管理员身份调用。
        """
        self._actor_id = actor_id
        return self

    def actor_id(self):
        """返回当前设置的代操作员工标识。"""
        return self._actor_id

    def _admin_only_paths(self):
        return {
            '/v1/agents/create', '/v1/agents/update', '/v1/agents/delete',
            '/v1/agents/createModelService', '/v1/agents/updateModelService',
            '/v1/agents/deleteModelService', '/v1/agents/checkModelConnectivity',
            '/v1/agents/mcps/create', '/v1/agents/mcps/update', '/v1/agents/mcps/delete',
            '/v1/agents/mcps/tools/list',
        }

    def _actor_headers(self, path):
        if not self._actor_id:
            return {}
        p = path
        if isinstance(p, bytes):
            p = p.decode('utf-8')
        if p.split('?', 1)[0] in self._admin_only_paths():
            return {}
        return {self.HEADER_ACTOR_ID: self._actor_id.encode('utf-8') if isinstance(self._actor_id, str) else self._actor_id}

    def cancel_turn(self, request, config=None):
        """
        cancel_turn

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CancelTurnResponse data
        :rtype: CancelTurnResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_TURN,
            AgentworksClient.CONSTANT_CANCEL,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=CancelTurnResponse
        )

    def check_model_connectivity(self, request, config=None):
        """
        check_model_connectivity

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CheckModelConnectivityResponse data
        :rtype: CheckModelConnectivityResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_CHECK_MODEL_CONNECTIVITY,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CheckModelConnectivityResponse,
        )

    def create_agent(self, request, config=None):
        """
        create_agent

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAgentResponse data
        :rtype: CreateAgentResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_CREATE
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateAgentResponse,
        )

    def create_mcp(self, request, config=None):
        """
        create_mcp

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateMcpResponse data
        :rtype: CreateMcpResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_CREATE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=CreateMcpResponse
        )

    def create_model_service(self, request, config=None):
        """
        create_model_service

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateModelServiceResponse data
        :rtype: CreateModelServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_CREATE_MODEL_SERVICE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateModelServiceResponse,
        )

    def create_session(self, request, config=None):
        """
        create_session

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateSessionResponse data
        :rtype: CreateSessionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_SESSIONS
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CreateSessionResponse,
        )

    def delete_agent(self, request, config=None):
        """
        delete_agent

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteAgentResponse data
        :rtype: DeleteAgentResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_DELETE
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=DeleteAgentResponse,
        )

    def delete_conversation(self, request, config=None):
        """
        delete_conversation

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteConversationResponse data
        :rtype: DeleteConversationResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_DELETE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=DeleteConversationResponse,
        )

    def delete_file(self, request, config=None):
        """
        delete_file

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteFileResponse data
        :rtype: DeleteFileResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_FILES,
            AgentworksClient.CONSTANT_DELETE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=DeleteFileResponse
        )

    def delete_mcp(self, request, config=None):
        """
        delete_mcp

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteMcpResponse data
        :rtype: DeleteMcpResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_DELETE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=DeleteMcpResponse
        )

    def delete_model_service(self, request, config=None):
        """
        delete_model_service

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteModelServiceResponse data
        :rtype: DeleteModelServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_DELETE_MODEL_SERVICE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=DeleteModelServiceResponse,
        )

    def download_file(self, request, config=None):
        """
        download_file

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_FILES,
            AgentworksClient.CONSTANT_DOWNLOAD,
        )
        headers = self._actor_headers(path)
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=BceStreamResponse,
        )

    def query_a_single_chat_record(self, request, config=None):
        """
        query_a_single_chat_record

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryASingleChatRecordResponse data
        :rtype: QueryASingleChatRecordResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_MESSAGES,
            AgentworksClient.CONSTANT_GET,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryASingleChatRecordResponse,
        )

    def query_a_single_session(self, request, config=None):
        """
        query_a_single_session

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryASingleSessionResponse data
        :rtype: QueryASingleSessionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_GET,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryASingleSessionResponse,
        )

    def query_agent_details(self, request, config=None):
        """
        query_agent_details

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryAgentDetailsResponse data
        :rtype: QueryAgentDetailsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_GET
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryAgentDetailsResponse,
        )

    def query_agent_list(self, request, config=None):
        """
        query_agent_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryAgentListResponse data
        :rtype: QueryAgentListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_LIST
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryAgentListResponse,
        )

    def query_chat_history_list(self, request, config=None):
        """
        query_chat_history_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryChatHistoryListResponse data
        :rtype: QueryChatHistoryListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_MESSAGES,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryChatHistoryListResponse,
        )

    def query_file_list(self, request, config=None):
        """
        query_file_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryFileListResponse data
        :rtype: QueryFileListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_FILES,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryFileListResponse,
        )

    def query_mcp_details(self, request, config=None):
        """
        query_mcp_details

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryMcpDetailsResponse data
        :rtype: QueryMcpDetailsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_GET,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryMcpDetailsResponse,
        )

    def query_mcp_list(self, request, config=None):
        """
        query_mcp_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryMcpListResponse data
        :rtype: QueryMcpListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryMcpListResponse,
        )

    def query_mcp_tool_list(self, request, config=None):
        """
        query_mcp_tool_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryMcpToolListResponse data
        :rtype: QueryMcpToolListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_TOOLS,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryMcpToolListResponse,
        )

    def query_model_list(self, request, config=None):
        """
        query_model_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QueryModelListResponse data
        :rtype: QueryModelListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MODELS,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QueryModelListResponse,
        )

    def query_session_list(self, request, config=None):
        """
        query_session_list

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing QuerySessionListResponse data
        :rtype: QuerySessionListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_LIST,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=QuerySessionListResponse,
        )

    def subscribe_session_events(self, request, config=None):
        """
        subscribe_session_events

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SubscribeSessionEventsResponse data
        :rtype: SubscribeSessionEventsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_EVENTS,
        )
        headers = {b'Accept': b'text/event-stream'}
        headers.update(self._actor_headers(path))
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            headers=headers,
            config=merged_config,
            body_parser=handler.parse_stream,
            model=BceStreamResponse,
        )

    def synchronize_message_sending(self, request, config=None):
        """
        synchronize_message_sending

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SynchronizeMessageSendingResponse data
        :rtype: SynchronizeMessageSendingResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_SESSIONS,
            AgentworksClient.CONSTANT_MESSAGE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=SynchronizeMessageSendingResponse,
        )

    def update_agent(self, request, config=None):
        """
        update_agent

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateAgentResponse data
        :rtype: UpdateAgentResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', AgentworksClient.CONSTANT_V1, AgentworksClient.CONSTANT_AGENTS, AgentworksClient.CONSTANT_UPDATE
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateAgentResponse,
        )

    def update_mcp(self, request, config=None):
        """
        update_mcp

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateMcpResponse data
        :rtype: UpdateMcpResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_MCPS,
            AgentworksClient.CONSTANT_UPDATE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=UpdateMcpResponse
        )

    def update_model_service(self, request, config=None):
        """
        update_model_service

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UpdateModelServiceResponse data
        :rtype: UpdateModelServiceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_UPDATE_MODEL_SERVICE,
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=UpdateModelServiceResponse,
        )

    def upload_file(self, request, config=None):
        """
        upload_file

        :param request: Request entity containing all parameters
        :type request: AgentworksClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing UploadFileResponse data
        :rtype: UploadFileResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            AgentworksClient.CONSTANT_V1,
            AgentworksClient.CONSTANT_AGENTS,
            AgentworksClient.CONSTANT_FILES,
            AgentworksClient.CONSTANT_UPLOAD,
        )
        headers = self._actor_headers(path)
        body, content_type = self._build_upload_multipart(request)
        headers[b'Content-Type'] = content_type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=body, headers=headers, config=merged_config, model=UploadFileResponse
        )

    @staticmethod
    def _build_upload_multipart(request):
        """把文件编码成服务端要求的 multipart/form-data：第一个 part 字段名固定为 file。"""
        boundary = '----AgentworksBoundary' + uuid.uuid4().hex
        data = request.file
        if isinstance(data, str):
            data = data.encode('utf-8')
        elif hasattr(data, 'read'):
            data = data.read()
        if data is None:
            data = b''
        file_name = getattr(request, 'file_name', None) or 'file'
        content_type = getattr(request, 'content_type', None) or mimetypes.guess_type(file_name)[0] or 'application/octet-stream'
        safe_name = str(file_name).replace('\\', '\\\\').replace('"', '\\"').replace('\r', '').replace('\n', '')
        buf = io.BytesIO()
        buf.write(('--' + boundary + '\r\n').encode('utf-8'))
        buf.write(('Content-Disposition: form-data; name="file"; filename="' + safe_name + '"\r\n').encode('utf-8'))
        buf.write(('Content-Type: ' + content_type + '\r\n\r\n').encode('utf-8'))
        buf.write(data)
        buf.write(('\r\n--' + boundary + '--\r\n').encode('utf-8'))
        return buf.getvalue(), ('multipart/form-data; boundary=' + boundary).encode('utf-8')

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
            body_parser = _parse_json_result_envelope
        if headers is None:
            headers = {b'Accept': b'*/*', b'Content-Type': b'application/json;charset=utf-8'}
        sign_fn, params = self._choose_signer(config, params)
        return bce_http_client.send_request(
            config, sign_fn, [handler.parse_error, body_parser], http_method, path, body, headers, params, model=model
        )
