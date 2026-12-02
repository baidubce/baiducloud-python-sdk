"""
PipelineDest information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PipelineDest(AbstractModel):
    """
    PipelineDest
    """

    def __init__(
        self,
        alias=None,
        project=None,
        log_store_name=None,
        region=None,
        user_id=None,
        ak=None,
        sk=None,
        role_name=None,
        start_time=None,
        end_time=None,
    ):
        """
        Initialize PipelineDest instance.

        :param alias: 目的端别名，供 `output` 函数指定输出目标
        :type alias: str (optional)

        :param project: 目的日志集所属日志组，不传或为空时服务端记为 `default`
        :type project: str (optional)

        :param log_store_name: 目的日志集名称。日志集必须存在，否则创建失败
        :type log_store_name: str (optional)

        :param region: 目的端所在地域。不传时使用当前地域。跨地域时服务端按该地域查询日志集
        :type region: str (optional)

        :param user_id: 目的端所属账号 ID。不传时使用当前账号。跨账号投递时必填
        :type user_id: str (optional)

        :param ak: 跨账号投递时的 Access Key。响应中会脱敏，只保留首 4 位和尾 4 位
        :type ak: str (optional)

        :param sk: 跨账号投递时的 Secret Key。响应中会脱敏，只保留首 4 位和尾 4 位
        :type sk: str (optional)

        :param role_name: 跨账号投递时使用的角色名
        :type role_name: str (optional)

        :param start_time: 目的端不使用该字段，固定为空串
        :type start_time: str (optional)

        :param end_time: 目的端不使用该字段，固定为空串
        :type end_time: str (optional)
        """
        super().__init__()
        self.alias = alias
        self.project = project
        self.log_store_name = log_store_name
        self.region = region
        self.user_id = user_id
        self.ak = ak
        self.sk = sk
        self.role_name = role_name
        self.start_time = start_time
        self.end_time = end_time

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
        if self.alias is not None:
            result['alias'] = self.alias
        if self.project is not None:
            result['project'] = self.project
        if self.log_store_name is not None:
            result['logStoreName'] = self.log_store_name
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
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.end_time is not None:
            result['endTime'] = self.end_time
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PipelineDest

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('logStoreName') is not None:
            self.log_store_name = m.get('logStoreName')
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
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        return self
