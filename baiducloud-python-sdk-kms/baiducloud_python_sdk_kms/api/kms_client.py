"""
Client for KMS and secret management.
"""

import copy
import json

from baiducloud_python_sdk_core import protocol, utils
from baiducloud_python_sdk_core.bce_base_client import BceBaseClient
from baiducloud_python_sdk_core.bce_client_configuration import BceClientConfiguration
from baiducloud_python_sdk_core.exception import BceServerError
from baiducloud_python_sdk_core.http import bce_http_client
from baiducloud_python_sdk_core.http import handler
from baiducloud_python_sdk_core.http import http_methods
from baiducloud_python_sdk_kms.models.calculate_digest_response import CalculateDigestResponse
from baiducloud_python_sdk_kms.models.create_key_response import CreateKeyResponse
from baiducloud_python_sdk_kms.models.create_secret_response import CreateSecretResponse
from baiducloud_python_sdk_kms.models.decrypt_response import DecryptResponse
from baiducloud_python_sdk_kms.models.describe_key_response import DescribeKeyResponse
from baiducloud_python_sdk_kms.models.enable_rotation_response import EnableRotationResponse
from baiducloud_python_sdk_kms.models.encrypt_response import EncryptResponse
from baiducloud_python_sdk_kms.models.generate_data_key_response import GenerateDataKeyResponse
from baiducloud_python_sdk_kms.models.get_parameters_for_import_response import GetParametersForImportResponse
from baiducloud_python_sdk_kms.models.get_secret_info_response import GetSecretInfoResponse
from baiducloud_python_sdk_kms.models.get_secret_value_response import GetSecretValueResponse
from baiducloud_python_sdk_kms.models.list_secrets_response import ListSecretsResponse
from baiducloud_python_sdk_kms.models.put_secret_value_response import PutSecretValueResponse
from baiducloud_python_sdk_kms.models.schedule_key_deletion_response import ScheduleKeyDeletionResponse
from baiducloud_python_sdk_kms.models.sign_response import SignResponse
from baiducloud_python_sdk_kms.models.verify_response import VerifyResponse


def _parse_kms_error(http_response, response):
    """Some SSM errors only include the request ID in the headers (Core 0.0.6/0.0.7)."""
    if http_response.status < 300:
        return handler.parse_error(http_response, response)

    body = http_response.read()
    try:
        data = json.loads(body.decode('utf-8')) if body else {}
    except ValueError:
        data = {}
    fields = {k.lower(): v for k, v in data.items()} if isinstance(data, dict) else {}
    raise BceServerError(
        fields.get('message') or http_response.reason,
        status_code=http_response.status,
        code=fields.get('code'),
        request_id=fields.get('requestid') or response.metadata.get('x-bce-request-id'),
    )


class KmsClient(BceBaseClient):
    """
    kms base sdk client
    """

    CONSTANT_SSM = b'ssm'
    DEFAULT_ENDPOINT = b'https://bkm.bj.baidubce.com'

    def __init__(self, config=None):
        """
        Initialize the kms client.

        :param config: Client configuration
        :type config: BceClientConfiguration
        """
        config = copy.copy(config) if config is not None else BceClientConfiguration()
        if config.endpoint is None:
            config.endpoint = self.DEFAULT_ENDPOINT
        if config.protocol is None:
            config.protocol = protocol.HTTP if config.endpoint.startswith(b'http://') else protocol.HTTPS
        super().__init__(config)

    def calculate_digest(self, request, config=None):
        """
        calculate_digest

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CalculateDigestResponse data
        :rtype: CalculateDigestResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'CalculateDigest'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CalculateDigestResponse,
        )

    def cancel_key_deletion(self, request, config=None):
        """
        cancel_key_deletion

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'CancelKeyDeletion'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def create_key(self, request, config=None):
        """
        create_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateKeyResponse data
        :rtype: CreateKeyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'CreateKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateKeyResponse,
        )

    def create_secret(self, request, config=None):
        """
        create_secret

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing CreateSecretResponse data
        :rtype: CreateSecretResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', KmsClient.CONSTANT_SSM)
        params = {}
        params['action'] = 'CreateSecret'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=CreateSecretResponse,
        )

    def decrypt(self, request, config=None):
        """
        decrypt

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DecryptResponse data
        :rtype: DecryptResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'Decrypt'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DecryptResponse,
        )

    def describe_key(self, request, config=None):
        """
        describe_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing DescribeKeyResponse data
        :rtype: DescribeKeyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'DescribeKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=DescribeKeyResponse,
        )

    def disable_key(self, request, config=None):
        """
        disable_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'DisableKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def enable_key(self, request, config=None):
        """
        enable_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'EnableKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def enable_rotation(self, request, config=None):
        """
        enable_rotation

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing EnableRotationResponse data
        :rtype: EnableRotationResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'EnableRotation'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=EnableRotationResponse,
        )

    def encrypt(self, request, config=None):
        """
        encrypt

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing EncryptResponse data
        :rtype: EncryptResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'Encrypt'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=EncryptResponse,
        )

    def generate_data_key(self, request, config=None):
        """
        generate_data_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GenerateDataKeyResponse data
        :rtype: GenerateDataKeyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'GenerateDataKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=GenerateDataKeyResponse,
        )

    def get_parameters_for_import(self, request, config=None):
        """
        get_parameters_for_import

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetParametersForImportResponse data
        :rtype: GetParametersForImportResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'GetParametersForImport'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=GetParametersForImportResponse,
        )

    def get_secret_info(self, request, config=None):
        """
        get_secret_info

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetSecretInfoResponse data
        :rtype: GetSecretInfoResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', KmsClient.CONSTANT_SSM)
        params = {}
        params['action'] = 'GetSecretInfo'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=GetSecretInfoResponse,
        )

    def get_secret_value(self, request, config=None):
        """
        get_secret_value

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing GetSecretValueResponse data
        :rtype: GetSecretValueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', KmsClient.CONSTANT_SSM)
        params = {}
        params['action'] = 'GetSecretValue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=GetSecretValueResponse,
        )

    def import_asymmetric_key(self, request, config=None):
        """
        import_asymmetric_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'ImportAsymmetricKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def import_key(self, request, config=None):
        """
        import_key

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response
        :rtype: baiducloud_python_sdk_core.bce_response.BceResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'ImportKey'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST, path=path, body=request.to_json_string(), params=params, config=merged_config
        )

    def list_secrets(self, request, config=None):
        """
        list_secrets

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ListSecretsResponse data
        :rtype: ListSecretsResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', KmsClient.CONSTANT_SSM)
        params = {}
        params['action'] = 'ListSecrets'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ListSecretsResponse,
        )

    def put_secret_value(self, request, config=None):
        """
        put_secret_value

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing PutSecretValueResponse data
        :rtype: PutSecretValueResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = utils.append_uri(b'/', KmsClient.CONSTANT_SSM)
        params = {}
        params['action'] = 'PutSecretValue'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=PutSecretValueResponse,
        )

    def schedule_key_deletion(self, request, config=None):
        """
        schedule_key_deletion

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing ScheduleKeyDeletionResponse data
        :rtype: ScheduleKeyDeletionResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'ScheduleKeyDeletion'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=ScheduleKeyDeletionResponse,
        )

    def sign(self, request, config=None):
        """
        sign

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing SignResponse data
        :rtype: SignResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'Sign'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=SignResponse,
        )

    def verify(self, request, config=None):
        """
        verify

        :param request: Request entity containing all parameters
        :type request: KmsClientRequest
        :param config: Optional request configuration override
        :type config: baiducloud_python_sdk_core.BceClientConfiguration

        :return: API response containing VerifyResponse data
        :rtype: VerifyResponse

        :raises BceClientError: Client error (network failure, invalid parameters, etc.)
        :raises BceServerError: Server error (4xx/5xx HTTP status codes)
        """
        path = b'/'
        params = {}
        params['action'] = 'Verify'
        merged_config = self._create_request_with_host(request, config)
        return self._send_request(
            http_methods.POST,
            path=path,
            body=request.to_json_string(),
            params=params,
            config=merged_config,
            model=VerifyResponse,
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
            config, sign_fn, [_parse_kms_error, body_parser], http_method, path, body, headers, params, model=model
        )
