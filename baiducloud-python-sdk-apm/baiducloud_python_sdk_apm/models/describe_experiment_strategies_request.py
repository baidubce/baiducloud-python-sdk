"""
Request entity for DescribeExperimentStrategiesRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeExperimentStrategiesRequest(AbstractModel):
    """
    Request entity for DescribeExperimentStrategiesRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, page_no, page_size, name=None, dataset_id=None, evaluation_llm_api_id=None, order_by=None, order=None
    ):
        """
        Initialize DescribeExperimentStrategiesRequest request entity.

        :param name: 按策略名称筛选。
        :type name: str (optional)

        :param dataset_id: 按数据集id筛选。
        :type dataset_id: str (optional)

        :param evaluation_llm_api_id: 按评估项目判定模型id筛选。
        :type evaluation_llm_api_id: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param order: 排序方向为选填，可选项为 asc - 升序 desc - 降序（默认）。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数。
        :type page_no: int (required)

        :param page_size: 每页数量，取值[1, 100]。
        :type page_size: int (required)
        """
        super().__init__()
        self.name = name
        self.dataset_id = dataset_id
        self.evaluation_llm_api_id = evaluation_llm_api_id
        self.order_by = order_by
        self.order = order
        self.page_no = page_no
        self.page_size = page_size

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
        if self.name is not None:
            result['name'] = self.name
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.evaluation_llm_api_id is not None:
            result['evaluationLlmApiId'] = self.evaluation_llm_api_id
        if self.order_by is not None:
            result['orderBy'] = self.order_by
        if self.order is not None:
            result['order'] = self.order
        if self.page_no is not None:
            result['pageNo'] = self.page_no
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribeExperimentStrategiesRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('evaluationLlmApiId') is not None:
            self.evaluation_llm_api_id = m.get('evaluationLlmApiId')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
