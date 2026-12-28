"""
ExperimentRunDataset information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ExperimentRunDataset(AbstractModel):
    """
    ExperimentRunDataset
    """

    def __init__(self, id=None, name=None, record_count=None):
        """
        Initialize ExperimentRunDataset instance.

        :param id: 数据集 ID。
        :type id: str (optional)

        :param name: 数据集名称。
        :type name: str (optional)

        :param record_count: 数据集记录数量。
        :type record_count: int (optional)
        """
        super().__init__()
        self.id = id
        self.name = name
        self.record_count = record_count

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
        if self.name is not None:
            result['name'] = self.name
        if self.record_count is not None:
            result['recordCount'] = self.record_count
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ExperimentRunDataset

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('recordCount') is not None:
            self.record_count = m.get('recordCount')
        return self
