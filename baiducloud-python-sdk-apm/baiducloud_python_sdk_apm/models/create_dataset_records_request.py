"""
Request entity for CreateDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.dataset_record import DatasetRecord


class CreateDatasetRecordsRequest(AbstractModel):
    """
    Request entity for CreateDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, dataset_ids, records):
        """
        Initialize CreateDatasetRecordsRequest request entity.

        :param dataset_ids: 数据集IDs。最多20个。当填多个时，records 会依次追加进每个数据集。
        :type dataset_ids: List[str] (required)

        :param records: 新增记录列表。最多100。
        :type records: List[DatasetRecord] (required)
        """
        super().__init__()
        self.dataset_ids = dataset_ids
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
        if self.dataset_ids is not None:
            result['datasetIds'] = self.dataset_ids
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
        :rtype: CreateDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('datasetIds') is not None:
            self.dataset_ids = m.get('datasetIds')
        if m.get('records') is not None:
            self.records = [DatasetRecord().from_dict(i) for i in m.get('records')]
        return self
