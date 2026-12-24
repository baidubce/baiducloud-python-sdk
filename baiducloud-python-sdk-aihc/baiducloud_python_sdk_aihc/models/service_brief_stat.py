"""
ServiceBriefStat information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ServiceBriefStat(AbstractModel):
    """
    ServiceBriefStat
    """

    def __init__(self, status=None, available_ins=None, total_ins=None, hazard=None, reason=None):
        """
        Initialize ServiceBriefStat instance.

        :param status: 服务状态，1:部署中 2:运行中 3:未运行 4:异常
        :type status: int (optional)

        :param available_ins: 可用实例数
        :type available_ins: int (optional)

        :param total_ins: 总实例数
        :type total_ins: int (optional)

        :param hazard: 是否存在坏卡风险，仅为true时返回
        :type hazard: bool (optional)

        :param reason: 异常信息（如果有）
        :type reason: str (optional)
        """
        super().__init__()
        self.status = status
        self.available_ins = available_ins
        self.total_ins = total_ins
        self.hazard = hazard
        self.reason = reason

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
        if self.status is not None:
            result['status'] = self.status
        if self.available_ins is not None:
            result['availableIns'] = self.available_ins
        if self.total_ins is not None:
            result['totalIns'] = self.total_ins
        if self.hazard is not None:
            result['hazard'] = self.hazard
        if self.reason is not None:
            result['reason'] = self.reason
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ServiceBriefStat

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('availableIns') is not None:
            self.available_ins = m.get('availableIns')
        if m.get('totalIns') is not None:
            self.total_ins = m.get('totalIns')
        if m.get('hazard') is not None:
            self.hazard = m.get('hazard')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        return self
