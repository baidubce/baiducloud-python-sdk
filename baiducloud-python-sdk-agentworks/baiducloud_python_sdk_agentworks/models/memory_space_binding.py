"""
MemorySpaceBinding information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class MemorySpaceBinding(AbstractModel):
    """
    MemorySpaceBinding
    """

    def __init__(self, memory_space_id=None, access_mode=None):
        """
        Initialize MemorySpaceBinding instance.

        :param memory_space_id: 空间资源 ID（ms- 前缀），不得在同一份 Agent 定义中重复。
        :type memory_space_id: str (optional)

        :param access_mode: 取值 read_write（默认）或 read_only；其他取值返回 400。
        :type access_mode: str (optional)
        """
        super().__init__()
        self.memory_space_id = memory_space_id
        self.access_mode = access_mode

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
        if self.memory_space_id is not None:
            result['memorySpaceId'] = self.memory_space_id
        if self.access_mode is not None:
            result['accessMode'] = self.access_mode
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MemorySpaceBinding

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('memorySpaceId') is not None:
            self.memory_space_id = m.get('memorySpaceId')
        if m.get('accessMode') is not None:
            self.access_mode = m.get('accessMode')
        return self
