"""
ReporterTypeConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ReporterTypeConfig(AbstractModel):
    """
    ReporterTypeConfig
    """

    def __init__(self, reporter_type=None, report_type_name=None, url_prefix=None):
        """
        Initialize ReporterTypeConfig instance.

        :param reporter_type: reporter_type attribute
        :type reporter_type: str (optional)

        :param report_type_name: 报告发送类型名称
        :type report_type_name: str (optional)

        :param url_prefix: webhook 地址前缀，配置接收方式时需拼接对应的 access_token 或 key
        :type url_prefix: str (optional)
        """
        super().__init__()
        self.reporter_type = reporter_type
        self.report_type_name = report_type_name
        self.url_prefix = url_prefix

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
        if self.reporter_type is not None:
            result['reporterType'] = self.reporter_type
        if self.report_type_name is not None:
            result['reportTypeName'] = self.report_type_name
        if self.url_prefix is not None:
            result['urlPrefix'] = self.url_prefix
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ReporterTypeConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('reporterType') is not None:
            self.reporter_type = m.get('reporterType')
        if m.get('reportTypeName') is not None:
            self.report_type_name = m.get('reportTypeName')
        if m.get('urlPrefix') is not None:
            self.url_prefix = m.get('urlPrefix')
        return self
