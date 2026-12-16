"""
Request entity for AddShardSetInstanceComponentResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class AddShardSetInstanceComponentResponse(BceResponse):
    """
    AddShardSetInstanceComponentResponse
    """

    def __init__(self, node_id=None):
        """
        Initialize AddShardSetInstanceComponentResponse response.

        :param node_id: 新增组件Id
        :type node_id: List[str] (optional)
        """
        super().__init__()
        self.node_id = node_id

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
        if self.node_id is not None:
            result['nodeId'] = self.node_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddShardSetInstanceComponentResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')
        return self
