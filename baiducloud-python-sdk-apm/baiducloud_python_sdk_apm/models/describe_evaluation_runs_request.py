"""
Request entity for DescribeEvaluationRunsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeEvaluationRunsRequest(AbstractModel):
    """
    Request entity for DescribeEvaluationRunsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        evaluation_strategy_id=None,
        name=None,
        state=None,
        llm_api_ids=None,
        mode=None,
        order_by=None,
        order=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize DescribeEvaluationRunsRequest request entity.

        :param evaluation_strategy_id: 按评估策略ID过滤。不传时查询当前用户默认APM实例下所有任务。
        :type evaluation_strategy_id: str (optional)

        :param name: 按任务自身名称搜索，部分匹配。
        :type name: str (optional)

        :param state: 按任务状态过滤，选填为RUNNING / COMPLETED / FAILED / TERMINATED。
        :type state: str (optional)

        :param llm_api_ids: 按任务引用的LLM API过滤，多值之间为或，最多16个，重复项去重。
        :type llm_api_ids: List[str] (optional)

        :param mode: 按运行模式筛选，可选项为 CONTINUOUS - 持续评估 BACKFILL - 评估历史数据。
        :type mode: str (optional)

        :param order_by: 排序字段，可选项为 createdTimestamp - 创建时间（默认）。
        :type order_by: str (optional)

        :param order: 排序方向为选填，可选项为 asc - 升序 desc - 降序（默认）。
        :type order: str (optional)

        :param page_no: 页码，从1开始计数，默认值为1。
        :type page_no: int (optional)

        :param page_size: 每页数量，取值[1, 100]，默认值为10。
        :type page_size: int (optional)
        """
        super().__init__()
        self.evaluation_strategy_id = evaluation_strategy_id
        self.name = name
        self.state = state
        self.llm_api_ids = llm_api_ids
        self.mode = mode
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
        if self.evaluation_strategy_id is not None:
            result['evaluationStrategyId'] = self.evaluation_strategy_id
        if self.name is not None:
            result['name'] = self.name
        if self.state is not None:
            result['state'] = self.state
        if self.llm_api_ids is not None:
            result['llmApiIds'] = self.llm_api_ids
        if self.mode is not None:
            result['mode'] = self.mode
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
        :rtype: DescribeEvaluationRunsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('evaluationStrategyId') is not None:
            self.evaluation_strategy_id = m.get('evaluationStrategyId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('llmApiIds') is not None:
            self.llm_api_ids = m.get('llmApiIds')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
