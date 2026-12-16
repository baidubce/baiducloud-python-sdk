"""
Request entity for GetReadOnlyNodeListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class GetReadOnlyNodeListResponse(BceResponse):
    """
    GetReadOnlyNodeListResponse
    """

    def __init__(self, read_only_list=None, comp_id=None, node_ids=None):
        """
        Initialize GetReadOnlyNodeListResponse response.

        :param read_only_list: 组件列表
        :type read_only_list: List[object] (optional)

        :param comp_id: 组件ID，即副本集的replicaSet
        :type comp_id: str (optional)

        :param node_ids: 指定组件的节点列表
        :type node_ids: List[str] (optional)
        """
        super().__init__()
        self.read_only_list = read_only_list
        self.comp_id = comp_id
        self.node_ids = node_ids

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
        if self.read_only_list is not None:
            result['readOnlyList'] = self.read_only_list
        if self.comp_id is not None:
            result['+compId'] = self.comp_id
        if self.node_ids is not None:
            result['+nodeIds'] = self.node_ids
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: GetReadOnlyNodeListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('readOnlyList') is not None:
            self.read_only_list = m.get('readOnlyList')
        if m.get('+compId') is not None:
            self.comp_id = m.get('+compId')
        if m.get('+nodeIds') is not None:
            self.node_ids = m.get('+nodeIds')
        return self
