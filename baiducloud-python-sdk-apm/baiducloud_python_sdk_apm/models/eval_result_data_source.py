"""
EvalResultDataSource information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class EvalResultDataSource(AbstractModel):
    """
    EvalResultDataSource
    """

    def __init__(self, source=None, granule=None):
        """
        Initialize EvalResultDataSource instance.

        :param source: 数据来源，可选项为 TRACE - 链路 TRAJECTORY - 轨迹 LOG - 日志 DATASET - 数据集。
        :type source: str (optional)

        :param granule: 数据粒度，可选项为 TRACE - 单轮对话 SESSION - 多轮会话。
        :type granule: str (optional)
        """
        super().__init__()
        self.source = source
        self.granule = granule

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
        if self.source is not None:
            result['source'] = self.source
        if self.granule is not None:
            result['granule'] = self.granule
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: EvalResultDataSource

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('granule') is not None:
            self.granule = m.get('granule')
        return self
