"""
Example for cloudflow client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_cloudflow.models.create_migration_from_list_response import CreateMigrationFromListResponse
from baiducloud_python_sdk_cloudflow.models.create_migration_task_response import CreateMigrationTaskResponse
from baiducloud_python_sdk_cloudflow.models.delete_migration_task_response import DeleteMigrationTaskResponse
from baiducloud_python_sdk_cloudflow.models.get_migration_result_response import GetMigrationResultResponse
from baiducloud_python_sdk_cloudflow.models.get_migration_task_response import GetMigrationTaskResponse
from baiducloud_python_sdk_cloudflow.models.list_agents_response import ListAgentsResponse
from baiducloud_python_sdk_cloudflow.models.list_migration_tasks_simple_response import (
    ListMigrationTasksSimpleResponse,
)
from baiducloud_python_sdk_cloudflow.models.pause_migration_task_response import PauseMigrationTaskResponse
from baiducloud_python_sdk_cloudflow.models.resume_migration_task_response import ResumeMigrationTaskResponse
from baiducloud_python_sdk_cloudflow.models.retry_migration_task_response import RetryMigrationTaskResponse

_logger = logging.getLogger(__name__)


class CloudflowClient(BceBaseClient):
    """
    cloudflow base sdk client
    """

    CONSTANT_V1 = b'v1'

    def __init__(self, config=None):
        """
        Initialize the cloudflow client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def create_migration_from_list(self, request, config=None):
        """
        create_migration_from_list

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateMigrationFromListResponse data
        :rtype: CreateMigrationFromListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['migrationFromList'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateMigrationFromListResponse,
        )

    def create_migration_task(self, request, config=None):
        """
        create_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateMigrationTaskResponse data
        :rtype: CreateMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['migration'] = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateMigrationTaskResponse,
        )

    def delete_migration_task(self, request, config=None):
        """
        delete_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DeleteMigrationTaskResponse data
        :rtype: DeleteMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['migration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.DELETE, path=path, params=params, config=merged_config, model=DeleteMigrationTaskResponse
        )

    def get_migration_result(self, request, config=None):
        """
        get_migration_result

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetMigrationResultResponse data
        :rtype: GetMigrationResultResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['resultMigration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetMigrationResultResponse
        )

    def get_migration_task(self, request, config=None):
        """
        get_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetMigrationTaskResponse data
        :rtype: GetMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['migration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=GetMigrationTaskResponse
        )

    def list_agents(self, config=None):
        """
        list_agents
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListAgentsResponse data
        :rtype: ListAgentsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['agentList'] = None
        return self._send_request(http_methods.GET, path=path, params=params, config=config, model=ListAgentsResponse)

    def list_migration_tasks_simple(self, config=None):
        """
        list_migration_tasks_simple
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListMigrationTasksSimpleResponse data
        :rtype: ListMigrationTasksSimpleResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['migrationList'] = None
        return self._send_request(
            http_methods.GET, path=path, params=params, config=config, model=ListMigrationTasksSimpleResponse
        )

    def pause_migration_task(self, request, config=None):
        """
        pause_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing PauseMigrationTaskResponse data
        :rtype: PauseMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['pauseMigration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, params=params, config=merged_config, model=PauseMigrationTaskResponse
        )

    def resume_migration_task(self, request, config=None):
        """
        resume_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ResumeMigrationTaskResponse data
        :rtype: ResumeMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['resumeMigration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, params=params, config=merged_config, model=ResumeMigrationTaskResponse
        )

    def retry_migration_task(self, request, config=None):
        """
        retry_migration_task

        :param request: Request entity containing all parameters
        :type request: CloudflowClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing RetryMigrationTaskResponse data
        :rtype: RetryMigrationTaskResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', CloudflowClient.CONSTANT_V1)
        headers = None
        params = {}
        params['retryMigration'] = None
        if request.task_id is not None:
            params['taskID'] = request.task_id
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, params=params, config=merged_config, model=RetryMigrationTaskResponse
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
