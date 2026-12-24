"""
SchedResSpec information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SchedResSpec(AbstractModel):
    """
    SchedResSpec
    """

    def __init__(self, cpus=None, memory=None):
        """
        Initialize SchedResSpec instance.

        :param cpus: 必填。CPU核数，大于0
        :type cpus: int (optional)

        :param memory: 必填。内存大小，单位GiB，大于0
        :type memory: int (optional)
        """
        super().__init__()
        self.cpus = cpus
        self.memory = memory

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
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SchedResSpec

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('cpus') is not None:
            self.cpus = m.get('cpus')
        if m.get('memory') is not None:
            self.memory = m.get('memory')
        return self
