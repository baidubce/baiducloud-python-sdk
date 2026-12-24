"""
Response model for DescribeServicePodsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_aihc.models.ins_info import InsInfo


class DescribeServicePodsResponse(BceResponse):
    """
    DescribeServicePodsResponse
    """

    def __init__(self, request_id=None, pods=None):
        """
        Initialize DescribeServicePodsResponse response.

        :param request_id: 请求唯一标识
        :type request_id: str (optional)

        :param pods: 实例列表
        :type pods: List[InsInfo] (optional)
        """
        super().__init__()
        self.request_id = request_id
        self.pods = pods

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
            result['requestId'] = self.request_id
        if self.pods is not None:
            result['pods'] = [i.to_dict() for i in self.pods]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeServicePodsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('pods') is not None:
            self.pods = [InsInfo().from_dict(i) for i in m.get('pods')]
        return self
