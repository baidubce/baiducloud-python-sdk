"""
TaskPhase information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TaskPhase(AbstractModel):
    """
    TaskPhase
    """

    def __init__(self, phase_id=None, phase_name=None, phase_result=None, phase_time=None, error_message=None):
        """
        Initialize TaskPhase instance.

        :param phase_id: 阶段 ID
        :type phase_id: int (optional)

        :param phase_name: phase_name attribute
        :type phase_name: str (optional)

        :param phase_result: 阶段状态，可选 [ doing, succeeded, failed ]
        :type phase_result: str (optional)

        :param phase_time: 阶段完成时间
        :type phase_time: datetime (optional)

        :param error_message: 错误信息，仅在阶段失败时返回
        :type error_message: str (optional)
        """
        super().__init__()
        self.phase_id = phase_id
        self.phase_name = phase_name
        self.phase_result = phase_result
        self.phase_time = phase_time
        self.error_message = error_message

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
        if self.phase_id is not None:
            result['phaseId'] = self.phase_id
        if self.phase_name is not None:
            result['phaseName'] = self.phase_name
        if self.phase_result is not None:
            result['phaseResult'] = self.phase_result
        if self.phase_time is not None:
            result['phaseTime'] = self.phase_time
        if self.error_message is not None:
            result['errorMessage'] = self.error_message
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TaskPhase

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('phaseId') is not None:
            self.phase_id = m.get('phaseId')
        if m.get('phaseName') is not None:
            self.phase_name = m.get('phaseName')
        if m.get('phaseResult') is not None:
            self.phase_result = m.get('phaseResult')
        if m.get('phaseTime') is not None:
            self.phase_time = m.get('phaseTime')
        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')
        return self
