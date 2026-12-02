"""
DebugDSLResult information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.debug_output import DebugOutput


class DebugDSLResult(AbstractModel):
    """
    DebugDSLResult
    """

    def __init__(self, total=None, outputs=None):
        """
        Initialize DebugDSLResult instance.

        :param total: 输出条数，等于输入的 `sampleLogs` 条数
        :type total: int (optional)

        :param outputs: 每条样例日志的调试结果，顺序与输入一致
        :type outputs: List[DebugOutput] (optional)
        """
        super().__init__()
        self.total = total
        self.outputs = outputs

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
        if self.total is not None:
            result['total'] = self.total
        if self.outputs is not None:
            result['outputs'] = [i.to_dict() for i in self.outputs]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DebugDSLResult

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('outputs') is not None:
            self.outputs = [DebugOutput().from_dict(i) for i in m.get('outputs')]
        return self
