"""
Request entity for CheckModelConnectivityRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CheckModelConnectivityRequest(AbstractModel):
    """
    Request entity for CheckModelConnectivityRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id=None, base_url=None, api_key=None):
        """
        Initialize CheckModelConnectivityRequest request entity.

        :param service_id: 检测已保存的模型服务，并回写检测结果。与 baseURL、apiKey 二选一。
        :type service_id: str (optional)

        :param base_url: 未传 serviceId 时按临时参数即时探测，不落库。
        :type base_url: str (optional)

        :param api_key: 同上，与 baseURL 配套传入。
        :type api_key: str (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.base_url = base_url
        self.api_key = api_key

    def to_dict(self):
        """
        Convert the request entity to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the request
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.service_id is not None:
            result['serviceId'] = self.service_id
        if self.base_url is not None:
            result['baseURL'] = self.base_url
        if self.api_key is not None:
            result['apiKey'] = self.api_key
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CheckModelConnectivityRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('baseURL') is not None:
            self.base_url = m.get('baseURL')
        if m.get('apiKey') is not None:
            self.api_key = m.get('apiKey')
        return self
