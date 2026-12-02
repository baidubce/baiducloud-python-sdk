"""
PipelineSrc information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PipelineSrc(AbstractModel):
    """
    PipelineSrc
    """

    def __init__(self, project=None, log_store_name=None, start_time=None, end_time=None, alias=None, region=None):
        """
        Initialize PipelineSrc instance.

        :param project: 源日志集所属日志组，不传或为空时服务端记为 `default`
        :type project: str (optional)

        :param log_store_name: 源日志集名称。日志集必须存在且属于当前账号，否则创建失败
        :type log_store_name: str (optional)

        :param start_time: start_time attribute
        :type start_time: str (optional)

        :param end_time: end_time attribute
        :type end_time: str (optional)

        :param alias: 源端不使用该字段，固定为空串
        :type alias: str (optional)

        :param region: 源端不使用该字段，固定为空串
        :type region: str (optional)
        """
        super().__init__()
        self.project = project
        self.log_store_name = log_store_name
        self.start_time = start_time
        self.end_time = end_time
        self.alias = alias
        self.region = region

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
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.alias is not None:
            result['alias'] = self.alias
        if self.region is not None:
            result['region'] = self.region
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PipelineSrc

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
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('alias') is not None:
            self.alias = m.get('alias')
        if m.get('region') is not None:
            self.region = m.get('region')
        return self
