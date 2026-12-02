"""
NumericDistribution information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class NumericDistribution(AbstractModel):
    """
    NumericDistribution
    """

    def __init__(self, min=None, max=None, sum=None, count=None, avg=None, bucket_edges=None, bucket_counts=None):
        """
        Initialize NumericDistribution instance.

        :param min: 最小值
        :type min: float (optional)

        :param max: 最大值
        :type max: float (optional)

        :param sum: 求和
        :type sum: float (optional)

        :param count: 成功解析成数值的取值个数（按出现次数加权）
        :type count: int (optional)

        :param avg: 平均值，即 `sum / count`
        :type avg: float (optional)

        :param bucket_edges: 等宽分桶边界，长度等于 `bucket_counts` 长度加 1
        :type bucket_edges: List[float] (optional)

        :param bucket_counts: 每个桶内的条数
        :type bucket_counts: List[int] (optional)
        """
        super().__init__()
        self.min = min
        self.max = max
        self.sum = sum
        self.count = count
        self.avg = avg
        self.bucket_edges = bucket_edges
        self.bucket_counts = bucket_counts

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
        if self.min is not None:
            result['min'] = self.min
        if self.max is not None:
            result['max'] = self.max
        if self.sum is not None:
            result['sum'] = self.sum
        if self.count is not None:
            result['count'] = self.count
        if self.avg is not None:
            result['avg'] = self.avg
        if self.bucket_edges is not None:
            result['bucket_edges'] = self.bucket_edges
        if self.bucket_counts is not None:
            result['bucket_counts'] = self.bucket_counts
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: NumericDistribution

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('min') is not None:
            self.min = m.get('min')
        if m.get('max') is not None:
            self.max = m.get('max')
        if m.get('sum') is not None:
            self.sum = m.get('sum')
        if m.get('count') is not None:
            self.count = m.get('count')
        if m.get('avg') is not None:
            self.avg = m.get('avg')
        if m.get('bucket_edges') is not None:
            self.bucket_edges = m.get('bucket_edges')
        if m.get('bucket_counts') is not None:
            self.bucket_counts = m.get('bucket_counts')
        return self
