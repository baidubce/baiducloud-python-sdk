"""
RelationConfiguration information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class RelationConfiguration(AbstractModel):
    """
    RelationConfiguration
    """

    def __init__(
        self,
        resource=None,
        status=None,
        event_type=None,
        name=None,
        var_resource_path=None,
        method=None,
        auth_type=None,
        domains=None,
        remark=None,
        brn=None,
        enabled=None,
        input=None,
        schedule_expression=None,
    ):
        """
        Initialize RelationConfiguration instance.

        :param resource: BOS 触发器订阅的资源
        :type resource: str (optional)

        :param status: BOS 或 CDN 触发器状态，可取 enabled 或 disabled
        :type status: str (optional)

        :param event_type: 触发器事件类型。BOS 场景可以传入多个事件类型；CDN 场景传入一个事件类型
        :type event_type: List[str] (optional)

        :param name: BOS 触发器名称
        :type name: str (optional)

        :param var_resource_path: HTTP 触发器的 URL 路径
        :type var_resource_path: str (optional)

        :param method: HTTP 触发器的方法，如 GET、HEAD
        :type method: str (optional)

        :param auth_type: HTTP 触发器的身份验证类型，可取 anonymous 或 iam
        :type auth_type: str (optional)

        :param domains: CDN 触发器的域名列表，事件类型为域名粒度时使用
        :type domains: List[str] (optional)

        :param remark: CDN 触发器的备注信息
        :type remark: str (optional)

        :param brn: Crontab 触发器关联的函数 BRN
        :type brn: str (optional)

        :param enabled: Crontab 触发器是否启用，可取 Enabled 或 Disabled
        :type enabled: str (optional)

        :param input: Crontab 触发器的输入配置
        :type input: str (optional)

        :param schedule_expression: Crontab 触发器的计划表达式
        :type schedule_expression: str (optional)
        """
        super().__init__()
        self.resource = resource
        self.status = status
        self.event_type = event_type
        self.name = name
        self.var_resource_path = var_resource_path
        self.method = method
        self.auth_type = auth_type
        self.domains = domains
        self.remark = remark
        self.brn = brn
        self.enabled = enabled
        self.input = input
        self.schedule_expression = schedule_expression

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
        if self.resource is not None:
            result['Resource'] = self.resource
        if self.status is not None:
            result['Status'] = self.status
        if self.event_type is not None:
            result['EventType'] = self.event_type
        if self.name is not None:
            result['Name'] = self.name
        if self.var_resource_path is not None:
            result['ResourcePath'] = self.var_resource_path
        if self.method is not None:
            result['Method'] = self.method
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type
        if self.domains is not None:
            result['Domains'] = self.domains
        if self.remark is not None:
            result['Remark'] = self.remark
        if self.brn is not None:
            result['Brn'] = self.brn
        if self.enabled is not None:
            result['Enabled'] = self.enabled
        if self.input is not None:
            result['Input'] = self.input
        if self.schedule_expression is not None:
            result['ScheduleExpression'] = self.schedule_expression
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RelationConfiguration

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('Resource') is not None:
            self.resource = m.get('Resource')
        if m.get('Status') is not None:
            self.status = m.get('Status')
        if m.get('EventType') is not None:
            self.event_type = m.get('EventType')
        if m.get('Name') is not None:
            self.name = m.get('Name')
        if m.get('ResourcePath') is not None:
            self.var_resource_path = m.get('ResourcePath')
        if m.get('Method') is not None:
            self.method = m.get('Method')
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')
        if m.get('Domains') is not None:
            self.domains = m.get('Domains')
        if m.get('Remark') is not None:
            self.remark = m.get('Remark')
        if m.get('Brn') is not None:
            self.brn = m.get('Brn')
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')
        if m.get('Input') is not None:
            self.input = m.get('Input')
        if m.get('ScheduleExpression') is not None:
            self.schedule_expression = m.get('ScheduleExpression')
        return self
