"""
VarDistribution information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.numeric_distribution import NumericDistribution


class VarDistribution(AbstractModel):
    """
    VarDistribution
    """

    def __init__(
        self,
        index=None,
        name=None,
        kind=None,
        cardinality=None,
        truncated=None,
        total=None,
        top_values=None,
        top_counts=None,
        numeric=None,
    ):
        """
        Initialize VarDistribution instance.

        :param index: 变量位序号，从 0 开始
        :type index: int (optional)

        :param name: 变量名，取掩码占位符，如 `<IP>`、`<NUM>`、`<Timestamp>`；Drain 通配位为 `<*>`
        :type name: str (optional)

        :param kind: 变量类型：`enum`（枚举）、`numeric`（数值）、`text`（文本）
        :type kind: str (optional)

        :param cardinality: 跟踪到的 distinct 取值数；达到上限时会偏小，此时 `truncated=true`
        :type cardinality: int (optional)

        :param truncated: distinct 取值数是否触达上限，即分布结果是否不完整
        :type truncated: bool (optional)

        :param total: 该变量位出现的总次数
        :type total: int (optional)

        :param top_values: Top-K 取值，按条数降序、取值升序排列
        :type top_values: List[str] (optional)

        :param top_counts: 与 `top_values` 一一对应的条数
        :type top_counts: List[int] (optional)

        :param numeric: numeric attribute
        :type numeric: NumericDistribution (optional)
        """
        super().__init__()
        self.index = index
        self.name = name
        self.kind = kind
        self.cardinality = cardinality
        self.truncated = truncated
        self.total = total
        self.top_values = top_values
        self.top_counts = top_counts
        self.numeric = numeric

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
        if self.index is not None:
            result['index'] = self.index
        if self.name is not None:
            result['name'] = self.name
        if self.kind is not None:
            result['kind'] = self.kind
        if self.cardinality is not None:
            result['cardinality'] = self.cardinality
        if self.truncated is not None:
            result['truncated'] = self.truncated
        if self.total is not None:
            result['total'] = self.total
        if self.top_values is not None:
            result['top_values'] = self.top_values
        if self.top_counts is not None:
            result['top_counts'] = self.top_counts
        if self.numeric is not None:
            result['numeric'] = self.numeric.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VarDistribution

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('index') is not None:
            self.index = m.get('index')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('kind') is not None:
            self.kind = m.get('kind')
        if m.get('cardinality') is not None:
            self.cardinality = m.get('cardinality')
        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')
        if m.get('total') is not None:
            self.total = m.get('total')
        if m.get('top_values') is not None:
            self.top_values = m.get('top_values')
        if m.get('top_counts') is not None:
            self.top_counts = m.get('top_counts')
        if m.get('numeric') is not None:
            self.numeric = NumericDistribution().from_dict(m.get('numeric'))
        return self
