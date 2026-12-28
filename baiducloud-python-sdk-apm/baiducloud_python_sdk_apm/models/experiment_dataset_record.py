"""
ExperimentDatasetRecord information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentDatasetRecord(AbstractModel):
    """
    ExperimentDatasetRecord
    """

    def __init__(self, id=None, data=None, created_timestamp=None):
        """
        Initialize ExperimentDatasetRecord instance.

        :param id: 资源 ID。
        :type id: str (optional)

        :param data: 数据集记录的原始 JSON 对象，键为数据集字段名，值保留原类型。
        :type data: object (optional)

        :param created_timestamp: 创建时间，使用 UTC 时间。
        :type created_timestamp: str (optional)
        """
        super().__init__()
        self.id = id
        self.data = data
        self.created_timestamp = created_timestamp

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.data is not None:
            result['data'] = self.data
        if self.created_timestamp is not None:
            result['createdTimestamp'] = self.created_timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentDatasetRecord

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('data') is not None:
            self.data = m.get('data')
        if m.get('createdTimestamp') is not None:
            self.created_timestamp = m.get('createdTimestamp')
        return self
