"""
Request entity for DescribeMetricCatalogsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bcm.models.metric_filter import MetricFilter


class DescribeMetricCatalogsRequest(AbstractModel):
    """
    Request entity for DescribeMetricCatalogsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        scope,
        resource_type,
        locale=None,
        catalog=None,
        filters=None,
        including_dimensions=None,
        excluding_dimensions=None,
    ):
        """
        Initialize DescribeMetricCatalogsRequest request entity.

        :param locale: locale parameter
        :type locale: str (optional)

        :param scope: 云产品标识，可通过DescribeResourceCatalogs接口获取，例如BCE_BCC
        :type scope: str (required)

        :param resource_type: 资源类型标识，可通过DescribeResourceCatalogs接口获取，例如Instance
        :type resource_type: str (required)

        :param catalog: 一级指标目录名称。按名称过滤目录时使用，名称匹配不区分大小写。未匹配时返回空数组
        :type catalog: str (optional)

        :param filters: filters parameter
        :type filters: List[MetricFilter] (optional)

        :param including_dimensions: 指标必须同时包含所有指定维度。仅匹配 metricDimensions，不包含 resourceIdentifiers
        :type including_dimensions: List[str] (optional)

        :param excluding_dimensions: 指标不能包含任一指定维度。仅匹配 metricDimensions，不包含 resourceIdentifiers
        :type excluding_dimensions: List[str] (optional)
        """
        super().__init__()
        self.locale = locale
        self.scope = scope
        self.resource_type = resource_type
        self.catalog = catalog
        self.filters = filters
        self.including_dimensions = including_dimensions
        self.excluding_dimensions = excluding_dimensions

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
        if self.scope is not None:
            result['scope'] = self.scope
        if self.resource_type is not None:
            result['resourceType'] = self.resource_type
        if self.catalog is not None:
            result['catalog'] = self.catalog
        if self.filters is not None:
            result['filters'] = [i.to_dict() for i in self.filters]
        if self.including_dimensions is not None:
            result['includingDimensions'] = self.including_dimensions
        if self.excluding_dimensions is not None:
            result['excludingDimensions'] = self.excluding_dimensions
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeMetricCatalogsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('locale') is not None:
            self.locale = m.get('locale')
        if m.get('scope') is not None:
            self.scope = m.get('scope')
        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')
        if m.get('catalog') is not None:
            self.catalog = m.get('catalog')
        if m.get('filters') is not None:
            self.filters = [MetricFilter().from_dict(i) for i in m.get('filters')]
        if m.get('includingDimensions') is not None:
            self.including_dimensions = m.get('includingDimensions')
        if m.get('excludingDimensions') is not None:
            self.excluding_dimensions = m.get('excludingDimensions')
        return self
