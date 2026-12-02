"""
PipelineObject information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PipelineObject(AbstractModel):
    """
    PipelineObject
    """

    def __init__(
        self,
        project=None,
        log_store_name=None,
        start_time=None,
        alias=None,
        region=None,
        user_id=None,
        ak=None,
        sk=None,
        role_name=None,
    ):
        """
        Initialize PipelineObject instance.

        :param project: 日志组名称
        :type project: str (optional)

        :param log_store_name: 日志集名称
        :type log_store_name: str (optional)

        :param start_time: 加工开始时间，UTC 时间。本接口不使用
        :type start_time: str (optional)

        :param alias: 输出目标别名。本接口不使用
        :type alias: str (optional)

        :param region: 地域。本接口不使用
        :type region: str (optional)

        :param user_id: 目标日志集所属用户。与当前用户不同时，服务端用 `ak`、`sk` 校验权限
        :type user_id: str (optional)

        :param ak: 访问目标日志集的 Access Key，仅跨用户目标需要
        :type ak: str (optional)

        :param sk: 访问目标日志集的 Secret Key，仅跨用户目标需要
        :type sk: str (optional)

        :param role_name: 角色名称。本接口不使用
        :type role_name: str (optional)
        """
        super().__init__()
        self.project = project
        self.log_store_name = log_store_name
        self.start_time = start_time
        self.alias = alias
        self.region = region
        self.user_id = user_id
        self.ak = ak
        self.sk = sk
        self.role_name = role_name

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
        if self.project is not None:
            result['project'] = self.project
        if self.log_store_name is not None:
            result['logStoreName'] = self.log_store_name
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.alias is not None:
            result['alias'] = self.alias
        if self.region is not None:
            result['region'] = self.region
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.ak is not None:
            result['ak'] = self.ak
        if self.sk is not None:
            result['sk'] = self.sk
        if self.role_name is not None:
            result['roleName'] = self.role_name
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PipelineObject

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('logStoreName') is not None:
            self.log_store_name = m.get('logStoreName')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('alias') is not None:
            self.alias = m.get('alias')
        if m.get('region') is not None:
            self.region = m.get('region')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('ak') is not None:
            self.ak = m.get('ak')
        if m.get('sk') is not None:
            self.sk = m.get('sk')
        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')
        return self
