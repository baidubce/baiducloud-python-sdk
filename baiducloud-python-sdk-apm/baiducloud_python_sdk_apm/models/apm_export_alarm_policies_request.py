"""
Request entity for ApmExportAlarmPoliciesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ApmExportAlarmPoliciesRequest(AbstractModel):
    """
    Request entity for ApmExportAlarmPoliciesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        policy_name=None,
        policy_ids=None,
        state=None,
        level=None,
        metric_kind=None,
        scope=None,
        notify_id=None,
        format=None,
    ):
        """
        Initialize ApmExportAlarmPoliciesRequest request entity.

        :param policy_name: 按策略名称筛选。
        :type policy_name: str (optional)

        :param policy_ids: 指定策略 ID 列表。匹配其中任一 ID 即可，空列表表示不按 ID 筛选。
        :type policy_ids: List[str] (optional)

        :param state: 策略状态。ENABLED 表示启用，DISABLED 表示禁用。
        :type state: str (optional)

        :param level: 报警等级。NOTICE、WARNING、MAJOR、CRITICAL 分别表示通知、警告、重要、严重。
        :type level: str (optional)

        :param metric_kind: 指标类别，例如 SERVER、CLIENT、DB、JVM 或 EXCEPTION。与 scope 同时指定时取交集。
        :type metric_kind: str (optional)

        :param scope: APM 表示应用性能监控，LLM 表示大模型监控。不传时查询两类策略。
        :type scope: str (optional)

        :param notify_id: 按关联的通知模板 ID 筛选。
        :type notify_id: str (optional)

        :param format: 小写 csv 或 json，默认 csv。CSV 使用带 BOM 的 UTF-8 编码，JSON 文件为策略对象数组。
        :type format: str (optional)
        """
        super().__init__()
        self.policy_name = policy_name
        self.policy_ids = policy_ids
        self.state = state
        self.level = level
        self.metric_kind = metric_kind
        self.scope = scope
        self.notify_id = notify_id
        self.format = format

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
        if self.policy_name is not None:
            result['policyName'] = self.policy_name
        if self.policy_ids is not None:
            result['policyIds'] = self.policy_ids
        if self.state is not None:
            result['state'] = self.state
        if self.level is not None:
            result['level'] = self.level
        if self.metric_kind is not None:
            result['metricKind'] = self.metric_kind
        if self.scope is not None:
            result['scope'] = self.scope
        if self.notify_id is not None:
            result['notifyId'] = self.notify_id
        if self.format is not None:
            result['format'] = self.format
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ApmExportAlarmPoliciesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')
        if m.get('policyIds') is not None:
            self.policy_ids = m.get('policyIds')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('level') is not None:
            self.level = m.get('level')
        if m.get('metricKind') is not None:
            self.metric_kind = m.get('metricKind')
        if m.get('scope') is not None:
            self.scope = m.get('scope')
        if m.get('notifyId') is not None:
            self.notify_id = m.get('notifyId')
        if m.get('format') is not None:
            self.format = m.get('format')
        return self
