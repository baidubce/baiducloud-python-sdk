"""
Request entity for QueryAgentListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryAgentListRequest(AbstractModel):
    """
    Request entity for QueryAgentListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, agent_name_prefix=None, harness_type=None, status=None, page_no=None, page_size=None):
        """
        Initialize QueryAgentListRequest request entity.

        :param agent_name_prefix: 名称最左前缀匹配。% 与 _ 会先被转义，传 % 时匹配字面字符，通常命中 0 条。
        :type agent_name_prefix: str (optional)

        :param harness_type: 等值过滤。不校验是否为已注册内核，传不存在的类型返回空列表。
        :type harness_type: str (optional)

        :param status: 按状态过滤：creating、created、failed、deleting；空即不过滤。未知值返回空列表。
        :type status: str (optional)

        :param page_no: 页码，默认 1；负数返回 400。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20，上限 100；负数或超限返回 400。
        :type page_size: int (optional)
        """
        super().__init__()
        self.agent_name_prefix = agent_name_prefix
        self.harness_type = harness_type
        self.status = status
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
        if self.agent_name_prefix is not None:
            result['agentNamePrefix'] = self.agent_name_prefix
        if self.harness_type is not None:
            result['harnessType'] = self.harness_type
        if self.status is not None:
            result['status'] = self.status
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
        :rtype: QueryAgentListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('agentNamePrefix') is not None:
            self.agent_name_prefix = m.get('agentNamePrefix')
        if m.get('harnessType') is not None:
            self.harness_type = m.get('harnessType')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
