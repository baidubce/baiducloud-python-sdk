"""
Response model for ListExecutionsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListExecutionsResponse(BceResponse):
    """
    ListExecutionsResponse
    """

    def __init__(self, executions=None, total=None):
        """
        Initialize ListExecutionsResponse response.

        :param executions: 执行记录对象数组。每项包括字符串字段和毫秒时间戳，字段定义见接口描述。
        :type executions: List[object] (optional)

        :param total: 可选。服务返回此字段时表示执行记录总数。缺省时总数未知，不能按 0 处理。
        :type total: int (optional)
        """
        super().__init__()
        self.executions = executions
        self.total = total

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
        if self.executions is not None:
            result['executions'] = self.executions
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListExecutionsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('executions') is not None:
            self.executions = m.get('executions')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self
