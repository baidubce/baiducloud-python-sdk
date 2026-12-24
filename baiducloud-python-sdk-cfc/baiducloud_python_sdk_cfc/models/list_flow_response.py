"""
Response model for ListFlowResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_cfc.models.flow_list_item import FlowListItem


class ListFlowResponse(BceResponse):
    """
    ListFlowResponse
    """

    def __init__(self, flows=None):
        """
        Initialize ListFlowResponse response.

        :param flows: 当前工作流列表。
        :type flows: List[FlowListItem] (optional)
        """
        super().__init__()
        self.flows = flows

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
        if self.flows is not None:
            result['flows'] = [i.to_dict() for i in self.flows]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListFlowResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('flows') is not None:
            self.flows = [FlowListItem().from_dict(i) for i in m.get('flows')]
        return self
