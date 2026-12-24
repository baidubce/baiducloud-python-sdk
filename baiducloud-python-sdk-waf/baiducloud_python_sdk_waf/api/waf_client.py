"""
Example for waf client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_waf.models.custom_rule_list_response import CustomRuleListResponse
from baiducloud_python_sdk_waf.models.domain_list_response import DomainListResponse
from baiducloud_python_sdk_waf.models.instance_list_response import InstanceListResponse
from baiducloud_python_sdk_waf.models.white_rule_list_response import WhiteRuleListResponse

_logger = logging.getLogger(__name__)


class WafClient(BceBaseClient):
    """
    waf base sdk client
    """

    VERSION_V1 = b'/v1'

    CONSTANT_WAF = b'waf'

    CONSTANT_CUSTOM_RULES = b'customRules'

    CONSTANT_LIST = b'list'

    CONSTANT_DOMAIN = b'domain'

    CONSTANT_INSTANCE = b'instance'

    CONSTANT_WHITE_RULES = b'whiteRules'

    def __init__(self, config=None):
        """
        Initialize the waf client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def custom_rule_list(self, request, config=None):
        """
        custom_rule_list

        :param request: Request entity containing all parameters
        :type request: WafClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CustomRuleListResponse data
        :rtype: CustomRuleListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            WafClient.VERSION_V1, WafClient.CONSTANT_WAF, WafClient.CONSTANT_CUSTOM_RULES, WafClient.CONSTANT_LIST
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=CustomRuleListResponse,
        )

    def domain_list(self, request, config=None):
        """
        domain_list

        :param request: Request entity containing all parameters
        :type request: WafClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DomainListResponse data
        :rtype: DomainListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            WafClient.VERSION_V1, WafClient.CONSTANT_WAF, WafClient.CONSTANT_DOMAIN, WafClient.CONSTANT_LIST
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), config=merged_config, model=DomainListResponse
        )

    def instance_list(self, request, config=None):
        """
        instance_list

        :param request: Request entity containing all parameters
        :type request: WafClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing InstanceListResponse data
        :rtype: InstanceListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            WafClient.VERSION_V1, WafClient.CONSTANT_WAF, WafClient.CONSTANT_INSTANCE, WafClient.CONSTANT_LIST
        )
        headers = None
        params = {}
        if request.domain is not None:
            params['domain'] = request.domain
        if request.page_no is not None:
            params['pageNo'] = request.page_no
        if request.page_size is not None:
            params['pageSize'] = request.page_size
        if request.status is not None:
            params['status'] = request.status
        if request.instance_name is not None:
            params['instanceName'] = request.instance_name
        if request.instance_id is not None:
            params['instanceId'] = request.instance_id
        if request.waf_type is not None:
            params['wafType'] = request.waf_type
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=InstanceListResponse
        )

    def white_rule_list(self, request, config=None):
        """
        white_rule_list

        :param request: Request entity containing all parameters
        :type request: WafClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing WhiteRuleListResponse data
        :rtype: WhiteRuleListResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            WafClient.VERSION_V1, WafClient.CONSTANT_WAF, WafClient.CONSTANT_WHITE_RULES, WafClient.CONSTANT_LIST
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            config=merged_config,
            model=WhiteRuleListResponse,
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
