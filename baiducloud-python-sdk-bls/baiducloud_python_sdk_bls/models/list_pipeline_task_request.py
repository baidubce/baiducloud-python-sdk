"""
Request entity for ListPipelineTaskRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ListPipelineTaskRequest(AbstractModel):
    """
    Request entity for ListPipelineTaskRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        project=None,
        pipeline_name_pattern=None,
        pipeline_id_pattern=None,
        log_store_name_pattern=None,
        state=None,
        order=None,
        order_by=None,
        page_no=None,
        page_size=None,
    ):
        """
        Initialize ListPipelineTaskRequest request entity.

        :param project: 按源端日志组精确匹配。源端未填日志组时按 `default` 参与匹配。不传表示不过滤
        :type project: str (optional)

        :param pipeline_name_pattern: 按任务名称模糊匹配，名称包含该字符串即命中。不传表示不过滤
        :type pipeline_name_pattern: str (optional)

        :param pipeline_id_pattern: 按任务 ID 模糊匹配，ID 包含该字符串即命中。不传表示不过滤
        :type pipeline_id_pattern: str (optional)

        :param log_store_name_pattern: 按源端日志集名称模糊匹配，任一源端的日志集名称包含该字符串即命中。不传表示不过滤
        :type log_store_name_pattern: str (optional)

        :param state: state parameter
        :type state: str (optional)

        :param order: 排序方向，只允许 `asc`、`desc`。不传时为 `desc`
        :type order: str (optional)

        :param order_by: order_by parameter
        :type order_by: str (optional)

        :param page_no: 页码，从 1 开始。不传或小于等于 0 时为 1
        :type page_no: int (optional)

        :param page_size: 每页条数。不传或小于等于 0 时为 10。代码没有上限
        :type page_size: int (optional)
        """
        super().__init__()
        self.project = project
        self.pipeline_name_pattern = pipeline_name_pattern
        self.pipeline_id_pattern = pipeline_id_pattern
        self.log_store_name_pattern = log_store_name_pattern
        self.state = state
        self.order = order
        self.order_by = order_by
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
        if self.project is not None:
            result['project'] = self.project
        if self.pipeline_name_pattern is not None:
            result['pipelineNamePattern'] = self.pipeline_name_pattern
        if self.pipeline_id_pattern is not None:
            result['pipelineIdPattern'] = self.pipeline_id_pattern
        if self.log_store_name_pattern is not None:
            result['logStoreNamePattern'] = self.log_store_name_pattern
        if self.state is not None:
            result['state'] = self.state
        if self.order is not None:
            result['order'] = self.order
        if self.order_by is not None:
            result['orderBy'] = self.order_by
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
        :rtype: ListPipelineTaskRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('project') is not None:
            self.project = m.get('project')
        if m.get('pipelineNamePattern') is not None:
            self.pipeline_name_pattern = m.get('pipelineNamePattern')
        if m.get('pipelineIdPattern') is not None:
            self.pipeline_id_pattern = m.get('pipelineIdPattern')
        if m.get('logStoreNamePattern') is not None:
            self.log_store_name_pattern = m.get('logStoreNamePattern')
        if m.get('state') is not None:
            self.state = m.get('state')
        if m.get('order') is not None:
            self.order = m.get('order')
        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
