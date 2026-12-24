"""
ResourceSpec information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ResourceSpec(AbstractModel):
    """
    ResourceSpec
    """

    def __init__(self, cpus=None, memory=None, accelerator_count=None, accelerator_cards=None, accelerator_type=None):
        """
        Initialize ResourceSpec instance.

        :param cpus: cpu核数
        :type cpus: int (optional)

        :param memory: 内存大小，单位GiB
        :type memory: int (optional)

        :param accelerator_count: 加速卡数量（整数）
        :type accelerator_count: int (optional)

        :param accelerator_cards: 加速卡数量，支持小数卡；存量服务可能不返回
        :type accelerator_cards: float (optional)

        :param accelerator_type: 加速芯片类型
        :type accelerator_type: str (optional)
        """
        super().__init__()
        self.cpus = cpus
        self.memory = memory
        self.accelerator_count = accelerator_count
        self.accelerator_cards = accelerator_cards
        self.accelerator_type = accelerator_type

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
        if self.cpus is not None:
            result['cpus'] = self.cpus
        if self.memory is not None:
            result['memory'] = self.memory
        if self.accelerator_count is not None:
            result['acceleratorCount'] = self.accelerator_count
        if self.accelerator_cards is not None:
            result['acceleratorCards'] = self.accelerator_cards
        if self.accelerator_type is not None:
            result['acceleratorType'] = self.accelerator_type
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ResourceSpec

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cpus') is not None:
            self.cpus = m.get('cpus')
        if m.get('memory') is not None:
            self.memory = m.get('memory')
        if m.get('acceleratorCount') is not None:
            self.accelerator_count = m.get('acceleratorCount')
        if m.get('acceleratorCards') is not None:
            self.accelerator_cards = m.get('acceleratorCards')
        if m.get('acceleratorType') is not None:
            self.accelerator_type = m.get('acceleratorType')
        return self
