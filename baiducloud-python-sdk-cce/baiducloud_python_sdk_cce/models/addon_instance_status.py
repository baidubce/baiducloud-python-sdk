"""
AddonInstanceStatus information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class AddonInstanceStatus(AbstractModel):
    """
    AddonInstanceStatus
    """

    def __init__(self, phase=None, code=None, message=None, trace_id=None):
        """
        Initialize AddonInstanceStatus instance.

        :param phase: 组件当前的状态
        :type phase: str (optional)

        :param code: 组件状态异常时，其错误码内容
        :type code: str (optional)

        :param message: 组件状态异常时，其错误详情
        :type message: str (optional)

        :param trace_id: 组件状态异常时，其故障ID
        :type trace_id: str (optional)
        """
        super().__init__()
        self.phase = phase
        self.code = code
        self.message = message
        self.trace_id = trace_id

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
        if self.phase is not None:
            result['phase'] = self.phase
        if self.code is not None:
            result['code'] = self.code
        if self.message is not None:
            result['message'] = self.message
        if self.trace_id is not None:
            result['traceID'] = self.trace_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AddonInstanceStatus

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('phase') is not None:
            self.phase = m.get('phase')
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('traceID') is not None:
            self.trace_id = m.get('traceID')
        return self
