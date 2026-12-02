"""
Request entity for ListTaskHostResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_bls.models.instance_status_response_v3 import InstanceStatusResponseV3


class ListTaskHostResponse(BceResponse):
    """
    ListTaskHostResponse
    """

    def __init__(self, total_size=None, offset=None, size=None, instances=None):
        """
        Initialize ListTaskHostResponse response.

        :param total_size: 符合条件的主机总数
        :type total_size: int (optional)

        :param offset: 本次查询使用的偏移
        :type offset: int (optional)

        :param size: 本次实际返回的主机条数
        :type size: int (optional)

        :param instances: 主机列表。任务未绑定主机时为空数组
        :type instances: List[InstanceStatusResponseV3] (optional)
        """
        super().__init__()
        self.total_size = total_size
        self.offset = offset
        self.size = size
        self.instances = instances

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
        if self.total_size is not None:
            result['totalSize'] = self.total_size
        if self.offset is not None:
            result['offset'] = self.offset
        if self.size is not None:
            result['size'] = self.size
        if self.instances is not None:
            result['instances'] = [i.to_dict() for i in self.instances]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListTaskHostResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('totalSize') is not None:
            self.total_size = m.get('totalSize')
        if m.get('offset') is not None:
            self.offset = m.get('offset')
        if m.get('size') is not None:
            self.size = m.get('size')
        if m.get('instances') is not None:
            self.instances = [InstanceStatusResponseV3().from_dict(i) for i in m.get('instances')]
        return self
