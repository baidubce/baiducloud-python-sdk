"""
Request entity for QueryFileListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.file_brief_resp import FileBriefResp


class QueryFileListResponse(BceResponse):
    """
    QueryFileListResponse
    """

    def __init__(self, total=None, size=None, list=None):
        """
        Initialize QueryFileListResponse response.

        :param total: 总条数。
        :type total: int (optional)

        :param size: 本页实际条数。
        :type size: int (optional)

        :param list: 文件列表，每项结构见 FileBriefResp。
        :type list: List[FileBriefResp] (optional)
        """
        super().__init__()
        self.total = total
        self.size = size
        self.list = list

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
        if self.total is not None:
            result['total'] = self.total
        if self.size is not None:
            result['size'] = self.size
        if self.list is not None:
            result['list'] = [i.to_dict() for i in self.list]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryFileListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('list') is not None:
            self.list = [FileBriefResp().from_dict(i) for i in m.get('list')]
        return self
