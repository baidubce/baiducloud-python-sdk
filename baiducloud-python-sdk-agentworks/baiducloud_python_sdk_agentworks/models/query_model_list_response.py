"""
Request entity for QueryModelListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_agentworks.models.model_item import ModelItem


class QueryModelListResponse(BceResponse):
    """
    QueryModelListResponse
    """

    def __init__(self, models=None, total=None, size=None):
        """
        Initialize QueryModelListResponse response.

        :param models: 当前页模型列表，每项结构见 ModelItem。
        :type models: List[ModelItem] (optional)

        :param total: 总条数。
        :type total: int (optional)

        :param size: 本页实际条数。
        :type size: int (optional)
        """
        super().__init__()
        self.models = models
        self.total = total
        self.size = size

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
        if self.models is not None:
            result['models'] = [i.to_dict() for i in self.models]
        if self.total is not None:
            result['total'] = self.total
        if self.size is not None:
            result['size'] = self.size
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryModelListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('models') is not None:
            self.models = [ModelItem().from_dict(i) for i in m.get('models')]
        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('size') is not None:
            self.size = m.get('size')
        return self
