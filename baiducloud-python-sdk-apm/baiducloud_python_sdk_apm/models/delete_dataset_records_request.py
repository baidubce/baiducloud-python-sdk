"""
Request entity for DeleteDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DeleteDatasetRecordsRequest(AbstractModel):
    """
    Request entity for DeleteDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, record_ids):
        """
        Initialize DeleteDatasetRecordsRequest request entity.

        :param id: 数据集 ID。
        :type id: str (required)

        :param record_ids: 记录ID列表，最大100个。
        :type record_ids: List[str] (required)
        """
        super().__init__()
        self.id = id
        self.record_ids = record_ids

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
        if self.id is not None:
            result['id'] = self.id
        if self.record_ids is not None:
            result['recordIds'] = self.record_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DeleteDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('recordIds') is not None:
            self.record_ids = m.get('recordIds')
        return self
