"""
Response model for GetComponentStatusV2Response.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cce.models.add_on_info import AddOnInfo


class GetComponentStatusV2Response(BceResponse):
    """
    GetComponentStatusV2Response
    """

    def __init__(self, request_id=None, items=None, code=None, message=None):
        """
        Initialize GetComponentStatusV2Response response.

        :param request_id: 请求 ID，问题定位提供该 ID
        :type request_id: str (optional)

        :param items: 组件查询结果。每个数组元素是一个组件的查询结果
        :type items: List[AddOnInfo] (optional)

        :param code: 错误代码，仅在请求失败时存在
        :type code: str (optional)

        :param message: 错误信息，仅在请求失败时存在
        :type message: str (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.items = items
        self.code = code
        self.message = message

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.request_id is not None:
            result['requestID'] = self.request_id
        if self.items is not None:
            result['items'] = [i.to_dict() for i in self.items]
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetComponentStatusV2Response

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        if m.get('items') is not None:
            self.items = [AddOnInfo().from_dict(i) for i in m.get('items')]
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        return self
