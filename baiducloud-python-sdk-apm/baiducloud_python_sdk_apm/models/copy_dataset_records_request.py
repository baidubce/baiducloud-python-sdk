"""
Request entity for CopyDatasetRecordsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class CopyDatasetRecordsRequest(AbstractModel):
    """
    Request entity for CopyDatasetRecordsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_dataset_id, target_dataset_ids, record_ids=None, query=None):
        """
        Initialize CopyDatasetRecordsRequest request entity.

        :param source_dataset_id: 源数据集ID。
        :type source_dataset_id: str (required)

        :param target_dataset_ids: 目标数据集ID列表，支持多选。
        :type target_dataset_ids: List[str] (required)

        :param record_ids: 勾选的记录ID列表。与 query 二选一（均不传表示复制源数据集全部记录）。
        :type record_ids: List[str] (optional)

        :param query: 按检索条件批量复制时的 BLS query。
        :type query: str (optional)
        """
        super().__init__()
        self.source_dataset_id = source_dataset_id
        self.target_dataset_ids = target_dataset_ids
        self.record_ids = record_ids
        self.query = query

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
        if self.source_dataset_id is not None:
            result['sourceDatasetId'] = self.source_dataset_id
        if self.target_dataset_ids is not None:
            result['targetDatasetIds'] = self.target_dataset_ids
        if self.record_ids is not None:
            result['recordIds'] = self.record_ids
        if self.query is not None:
            result['query'] = self.query
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CopyDatasetRecordsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceDatasetId') is not None:
            self.source_dataset_id = m.get('sourceDatasetId')
        if m.get('targetDatasetIds') is not None:
            self.target_dataset_ids = m.get('targetDatasetIds')
        if m.get('recordIds') is not None:
            self.record_ids = m.get('recordIds')
        if m.get('query') is not None:
            self.query = m.get('query')
        return self
