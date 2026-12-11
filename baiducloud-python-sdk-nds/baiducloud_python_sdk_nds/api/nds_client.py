"""
Example for nds client.
"""

import copy
import logging

from baiducloud_python_sdk_core import utils, bce_base_client
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_core.util import request_body_utils
from baiducloud_python_sdk_nds.models.create_analysis_path_response import CreateAnalysisPathResponse
from baiducloud_python_sdk_nds.models.create_diagnose_response import CreateDiagnoseResponse
from baiducloud_python_sdk_nds.models.create_mirror_session_response import CreateMirrorSessionResponse
from baiducloud_python_sdk_nds.models.create_rule_response import CreateRuleResponse
from baiducloud_python_sdk_nds.models.create_rule_group_response import CreateRuleGroupResponse
from baiducloud_python_sdk_nds.models.get_analysis_report_response import GetAnalysisReportResponse
from baiducloud_python_sdk_nds.models.get_diagnosis_detail_response import GetDiagnosisDetailResponse
from baiducloud_python_sdk_nds.models.list_diagnosis_response import ListDiagnosisResponse
from baiducloud_python_sdk_nds.models.list_history_diagnosis_response import ListHistoryDiagnosisResponse
from baiducloud_python_sdk_nds.models.list_mirror_sessions_response import ListMirrorSessionsResponse
from baiducloud_python_sdk_nds.models.list_rule_groups_response import ListRuleGroupsResponse
from baiducloud_python_sdk_nds.models.start_analysis_response import StartAnalysisResponse

_logger = logging.getLogger(__name__)


class NdsClient(BceBaseClient):
    """
    nds base sdk client
    """

    VERSION_V1 = b'/v1'

    CONSTANT_ANALYSIS_PATH = b'analysisPath'

    CONSTANT_REPORT = b'report'

    CONSTANT_TRAFFIC = b'traffic'

    CONSTANT_MIRROR = b'mirror'

    CONSTANT_RULE_GROUP = b'ruleGroup'

    CONSTANT_V1 = b'v1'

    CONSTANT_DIAGNOSIS = b'diagnosis'

    CONSTANT_RULE = b'rule'

    CONSTANT_SESSION = b'session'

    CONSTANT_RESOURCE_INSTANCE = b'resourceInstance'

    CONSTANT_HISTORY_DIAGNOSIS = b'historyDiagnosis'

    CONSTANT_ANALYSE = b'analyse'

    def __init__(self, config=None):
        """
        Initialize the nds client.

        :param config: Client configuration
        :type config: baidubce.BceClientConfiguration
        """
        bce_base_client.BceBaseClient.__init__(self, config)

    def create_analysis_path(self, request, config=None):
        """
        create_analysis_path

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateAnalysisPathResponse data
        :rtype: CreateAnalysisPathResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(NdsClient.VERSION_V1, NdsClient.CONSTANT_ANALYSIS_PATH)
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
            model=CreateAnalysisPathResponse,
        )

    def create_diagnose(self, request, config=None):
        """
        create_diagnose

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateDiagnoseResponse data
        :rtype: CreateDiagnoseResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', NdsClient.CONSTANT_V1, NdsClient.CONSTANT_DIAGNOSIS)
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
            model=CreateDiagnoseResponse,
        )

    def create_mirror_session(self, request, config=None):
        """
        create_mirror_session

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateMirrorSessionResponse data
        :rtype: CreateMirrorSessionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_TRAFFIC, NdsClient.CONSTANT_MIRROR, NdsClient.CONSTANT_SESSION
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
            model=CreateMirrorSessionResponse,
        )

    def create_rule(self, request, config=None):
        """
        create_rule

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateRuleResponse data
        :rtype: CreateRuleResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            request.traffic_mirror_rule_group_id,
            NdsClient.CONSTANT_RULE,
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
            model=CreateRuleResponse,
        )

    def create_rule_group(self, request, config=None):
        """
        create_rule_group

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateRuleGroupResponse data
        :rtype: CreateRuleGroupResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_TRAFFIC, NdsClient.CONSTANT_MIRROR, NdsClient.CONSTANT_RULE_GROUP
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
            model=CreateRuleGroupResponse,
        )

    def delete_analysis_path(self, request, config=None):
        """
        delete_analysis_path

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(NdsClient.VERSION_V1, NdsClient.CONSTANT_ANALYSIS_PATH, request.path_id)
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_analysis_report(self, request, config=None):
        """
        delete_analysis_report

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_ANALYSIS_PATH, NdsClient.CONSTANT_REPORT, request.report_id
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_rule(self, request, config=None):
        """
        delete_rule

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_RULE,
            request.traffic_mirror_rule_id,
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_rule_group(self, request, config=None):
        """
        delete_rule_group

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_RULE_GROUP,
            request.traffic_mirror_rule_group_id,
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def delete_traffic_image_session(self, request, config=None):
        """
        delete_traffic_image_session

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_SESSION,
            request.traffic_mirror_session_id,
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.DELETE, path=path, params=params, config=merged_config)

    def get_analysis_report(self, request, config=None):
        """
        get_analysis_report

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetAnalysisReportResponse data
        :rtype: GetAnalysisReportResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_ANALYSIS_PATH, NdsClient.CONSTANT_REPORT, request.report_id
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetAnalysisReportResponse)

    def get_diagnosis_detail(self, request, config=None):
        """
        get_diagnosis_detail

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetDiagnosisDetailResponse data
        :rtype: GetDiagnosisDetailResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/', NdsClient.CONSTANT_V1, NdsClient.CONSTANT_DIAGNOSIS, request.diagnosis_instance_id
        )
        headers = None
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.GET, path=path, config=merged_config, model=GetDiagnosisDetailResponse)

    def list_diagnosis(self, request, config=None):
        """
        list_diagnosis

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListDiagnosisResponse data
        :rtype: ListDiagnosisResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', NdsClient.CONSTANT_V1, NdsClient.CONSTANT_DIAGNOSIS)
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        if request.resource_type is not None:
            params['resourceType'] = request.resource_type
        if request.diagnosis_instance_status is not None:
            params['diagnosisInstanceStatus'] = request.diagnosis_instance_status
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListDiagnosisResponse
        )

    def list_history_diagnosis(self, request, config=None):
        """
        list_history_diagnosis

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListHistoryDiagnosisResponse data
        :rtype: ListHistoryDiagnosisResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            b'/',
            NdsClient.CONSTANT_V1,
            NdsClient.CONSTANT_DIAGNOSIS,
            NdsClient.CONSTANT_RESOURCE_INSTANCE,
            request.resource_instance_id,
            NdsClient.CONSTANT_HISTORY_DIAGNOSIS,
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListHistoryDiagnosisResponse
        )

    def list_mirror_sessions(self, request, config=None):
        """
        list_mirror_sessions

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListMirrorSessionsResponse data
        :rtype: ListMirrorSessionsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_TRAFFIC, NdsClient.CONSTANT_MIRROR, NdsClient.CONSTANT_SESSION
        )
        headers = None
        params = {}
        if request.source_type is not None:
            params['sourceType'] = request.source_type
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListMirrorSessionsResponse
        )

    def list_rule_groups(self, request, config=None):
        """
        list_rule_groups

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListRuleGroupsResponse data
        :rtype: ListRuleGroupsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_TRAFFIC, NdsClient.CONSTANT_MIRROR, NdsClient.CONSTANT_RULE_GROUP
        )
        headers = None
        params = {}
        if request.marker is not None:
            params['marker'] = request.marker
        if request.max_keys is not None:
            params['maxKeys'] = request.max_keys
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.GET, path=path, params=params, config=merged_config, model=ListRuleGroupsResponse
        )

    def start_analysis(self, request, config=None):
        """
        start_analysis

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing StartAnalysisResponse data
        :rtype: StartAnalysisResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1, NdsClient.CONSTANT_ANALYSIS_PATH, request.path_id, NdsClient.CONSTANT_ANALYSE
        )
        headers = None
        params = {}
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, params=params, config=merged_config, model=StartAnalysisResponse
        )

    def start_mirror_session(self, request, config=None):
        """
        start_mirror_session

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_SESSION,
            request.traffic_mirror_session_id,
        )
        headers = None
        params = {}
        params[request.action] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def stop_mirror_session(self, request, config=None):
        """
        stop_mirror_session

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_SESSION,
            request.traffic_mirror_session_id,
        )
        headers = None
        params = {}
        params[request.action] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(http_methods.PUT, path=path, params=params, config=merged_config)

    def update_rule(self, request, config=None):
        """
        update_rule

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_RULE,
            request.traffic_mirror_rule_id,
        )
        headers = None
        params = {}
        params[request.action] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def update_rule_group(self, request, config=None):
        """
        update_rule_group

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_RULE_GROUP,
            request.traffic_mirror_rule_group_id,
        )
        headers = None
        params = {}
        params[request.action] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.PUT, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def update_traffic_image_session(self, request, config=None):
        """
        update_traffic_image_session

        :param request: Request entity containing all parameters
        :type request: NdsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(
            NdsClient.VERSION_V1,
            NdsClient.CONSTANT_TRAFFIC,
            NdsClient.CONSTANT_MIRROR,
            NdsClient.CONSTANT_SESSION,
            request.traffic_mirror_session_id,
        )
        headers = None
        params = {}
        params[request.action] = None
        if request.client_token is not None:
            params['clientToken'] = request.client_token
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
