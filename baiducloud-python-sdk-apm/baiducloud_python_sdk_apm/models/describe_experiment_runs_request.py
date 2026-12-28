"""
Request entity for DescribeExperimentRunsRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribeExperimentRunsRequest(AbstractModel):
    """
    Request entity for DescribeExperimentRunsRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        begin_timestamp,
        end_timestamp,
        page_no,
        page_size,
        experiment_strategy_id=None,
        execute_type=None,
        dataset_id=None,
        state=None,
        name=None,
        evaluator_id=None,
        target_llm_id=None,
        target_agent_id=None,
        ids=None,
        order_by=None,
        order=None,
    ):
        """
        Initialize DescribeExperimentRunsRequest request entity.

        :param experiment_strategy_id: 按实验策略 ID 筛选。
        :type experiment_strategy_id: str (optional)

        :param execute_type: 按执行方式筛选。
        :type execute_type: str (optional)

        :param dataset_id: 按数据集ID筛选。
        :type dataset_id: str (optional)

        :param state: state parameter
        :type state: str (optional)

        :param name: 按实验记录名称筛选。
        :type name: str (optional)

        :param evaluator_id: 按评估器ID筛选。
        :type evaluator_id: str (optional)

        :param target_llm_id: 按实验对象LLM ID筛选。
        :type target_llm_id: str (optional)

        :param target_agent_id: 按实验对象Agent ID筛选。
        :type target_agent_id: str (optional)

        :param ids: 按实验记录ID筛选，最多填写5个记录ID。
        :type ids: List[str] (optional)

        :param begin_timestamp: 筛选开始时间，UTC时间。
        :type begin_timestamp: str (required)

        :param end_timestamp: 筛选结束时间，UTC时间。
        :type end_timestamp: str (required)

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
        self.experiment_strategy_id = experiment_strategy_id
        self.execute_type = execute_type
        self.dataset_id = dataset_id
        self.state = state
        self.name = name
        self.evaluator_id = evaluator_id
        self.target_llm_id = target_llm_id
        self.target_agent_id = target_agent_id
        self.ids = ids
        self.begin_timestamp = begin_timestamp
        self.end_timestamp = end_timestamp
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
        if self.experiment_strategy_id is not None:
            result['experimentStrategyId'] = self.experiment_strategy_id
        if self.execute_type is not None:
            result['executeType'] = self.execute_type
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.state is not None:
            result['state'] = self.state
        if self.name is not None:
            result['name'] = self.name
        if self.evaluator_id is not None:
            result['evaluatorId'] = self.evaluator_id
        if self.target_llm_id is not None:
            result['targetLlmId'] = self.target_llm_id
        if self.target_agent_id is not None:
            result['targetAgentId'] = self.target_agent_id
        if self.ids is not None:
            result['ids'] = self.ids
        if self.begin_timestamp is not None:
            result['beginTimestamp'] = self.begin_timestamp
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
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
        :rtype: DescribeExperimentRunsRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('experimentStrategyId') is not None:
            self.experiment_strategy_id = m.get('experimentStrategyId')
        if m.get('executeType') is not None:
            self.execute_type = m.get('executeType')
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('evaluatorId') is not None:
            self.evaluator_id = m.get('evaluatorId')
        if m.get('targetLlmId') is not None:
            self.target_llm_id = m.get('targetLlmId')
        if m.get('targetAgentId') is not None:
            self.target_agent_id = m.get('targetAgentId')
        if m.get('ids') is not None:
            self.ids = m.get('ids')
        if m.get('beginTimestamp') is not None:
            self.begin_timestamp = m.get('beginTimestamp')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
