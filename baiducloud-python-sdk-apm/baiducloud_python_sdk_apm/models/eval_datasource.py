"""
EvalDatasource information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalDatasource(AbstractModel):
    """
    EvalDatasource
    """

    def __init__(
        self, granule=None, session_idle_timeout_seconds=None, services=None, filter=None, filter_target=None
    ):
        """
        Initialize EvalDatasource instance.

        :param granule: 数据粒度。
        :type granule: str (optional)

        :param session_idle_timeout_seconds: session_idle_timeout_seconds attribute
        :type session_idle_timeout_seconds: int (optional)

        :param services: 应用名称列表。
        :type services: List[str] (optional)

        :param filter: 数据过滤表达式。
        :type filter: str (optional)

        :param filter_target: 过滤条件作用的对象。
        :type filter_target: str (optional)
        """
        super().__init__()
        self.granule = granule
        self.session_idle_timeout_seconds = session_idle_timeout_seconds
        self.services = services
        self.filter = filter
        self.filter_target = filter_target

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
        if self.granule is not None:
            result['granule'] = self.granule
        if self.session_idle_timeout_seconds is not None:
            result['sessionIdleTimeoutSeconds'] = self.session_idle_timeout_seconds
        if self.services is not None:
            result['services'] = self.services
        if self.filter is not None:
            result['filter'] = self.filter
        if self.filter_target is not None:
            result['filterTarget'] = self.filter_target
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalDatasource

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        if m.get('sessionIdleTimeoutSeconds') is not None:
            self.session_idle_timeout_seconds = m.get('sessionIdleTimeoutSeconds')
        if m.get('services') is not None:
            self.services = m.get('services')
        if m.get('filter') is not None:
            self.filter = m.get('filter')
        if m.get('filterTarget') is not None:
            self.filter_target = m.get('filterTarget')
        return self
