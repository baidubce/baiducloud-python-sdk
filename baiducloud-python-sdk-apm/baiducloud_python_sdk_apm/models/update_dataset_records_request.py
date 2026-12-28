"""
Request entity for UpdateDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.dataset_record import DatasetRecord


class UpdateDatasetRecordsRequest(AbstractModel):
    """
    Request entity for UpdateDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, records):
        """
        Initialize UpdateDatasetRecordsRequest request entity.

        :param id: 数据集 ID。
        :type id: str (required)

        :param records: 更新记录列表。
        :type records: List[DatasetRecord] (required)
        """
        super().__init__()
        self.id = id
        self.records = records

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
        if self.records is not None:
            result['records'] = [i.to_dict() for i in self.records]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('records') is not None:
            self.records = [DatasetRecord().from_dict(i) for i in m.get('records')]
        return self
