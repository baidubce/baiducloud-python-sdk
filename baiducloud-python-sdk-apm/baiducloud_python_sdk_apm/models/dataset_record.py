"""
DatasetRecord information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DatasetRecord(AbstractModel):
    """
    DatasetRecord
    """

    def __init__(self, id=None, input=None, expected_output=None, metadata=None, timestamp=None):
        """
        Initialize DatasetRecord instance.

        :param id: 数据集记录 ID。
        :type id: str (optional)

        :param input: 样本输入，支持字符串或 JSON 对象。
        :type input: object (optional)

        :param expected_output: 期望输出，支持字符串或 JSON 对象。
        :type expected_output: object (optional)

        :param metadata: 自定义 JSON 对象，键为元数据字段名，值可为字符串、数字或布尔值。
        :type metadata: object (optional)

        :param timestamp: 记录创建时间，UTC 时间。
        :type timestamp: str (optional)
        """
        super().__init__()
        self.id = id
        self.input = input
        self.expected_output = expected_output
        self.metadata = metadata
        self.timestamp = timestamp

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
        if self.input is not None:
            result['input'] = self.input
        if self.expected_output is not None:
            result['expectedOutput'] = self.expected_output
        if self.metadata is not None:
            result['metadata'] = self.metadata
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DatasetRecord

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('expectedOutput') is not None:
            self.expected_output = m.get('expectedOutput')
        if m.get('metadata') is not None:
            self.metadata = m.get('metadata')
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        return self
