"""
Request entity for DebugPipelineDSLRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DebugPipelineDSLRequest(AbstractModel):
    """
    Request entity for DebugPipelineDSLRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, dsl, sample_logs):
        """
        Initialize DebugPipelineDSLRequest request entity.

        :param dsl: 数据加工语句，不能为空。多条语句用换行分隔
        :type dsl: str (required)

        :param sample_logs: sample_logs parameter
        :type sample_logs: List[str] (required)
        """
        super().__init__()
        self.dsl = dsl
        self.sample_logs = sample_logs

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
        if self.dsl is not None:
            result['dsl'] = self.dsl
        if self.sample_logs is not None:
            result['sampleLogs'] = self.sample_logs
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DebugPipelineDSLRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dsl') is not None:
            self.dsl = m.get('dsl')
        if m.get('sampleLogs') is not None:
            self.sample_logs = m.get('sampleLogs')
        return self
