"""
Mapping information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class Mapping(AbstractModel):
    """
    Mapping
    """

    def __init__(self, input=None, expected_output=None, metadata=None):
        """
        Initialize Mapping instance.

        :param input: 输入映射，至少指定一个源字段。
        :type input: List[str] (optional)

        :param expected_output: 期望输出所用的源字段列表。
        :type expected_output: List[str] (optional)

        :param metadata: 写入元数据的源字段列表。
        :type metadata: List[str] (optional)
        """
        super().__init__()
        self.input = input
        self.expected_output = expected_output
        self.metadata = metadata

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
        if self.input is not None:
            result['input'] = self.input
        if self.expected_output is not None:
            result['expectedOutput'] = self.expected_output
        if self.metadata is not None:
            result['metadata'] = self.metadata
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: Mapping

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('expectedOutput') is not None:
            self.expected_output = m.get('expectedOutput')
        if m.get('metadata') is not None:
            self.metadata = m.get('metadata')
        return self
