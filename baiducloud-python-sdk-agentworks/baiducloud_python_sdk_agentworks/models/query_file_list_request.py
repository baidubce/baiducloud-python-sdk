"""
Request entity for QueryFileListRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class QueryFileListRequest(AbstractModel):
    """
    Request entity for QueryFileListRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self, source=None, agent_id=None, session_id=None, file_id=None, name=None, page_no=None, page_size=None
    ):
        """
        Initialize QueryFileListRequest request entity.

        :param source: 来源：agent_output 或 user_upload；空表示全部。
        :type source: str (optional)

        :param agent_id: 按 Agent 过滤。
        :type agent_id: str (optional)

        :param session_id: 按会话过滤。
        :type session_id: str (optional)

        :param file_id: 按文件 ID 精确匹配。
        :type file_id: str (optional)

        :param name: 按文件名最左前缀匹配，不超过 255 字符。
        :type name: str (optional)

        :param page_no: 页码，默认 1；负数返回 400。
        :type page_no: int (optional)

        :param page_size: 每页条数，默认 20，上限 100；负数或超限返回 400。
        :type page_size: int (optional)
        """
        super().__init__()
        self.source = source
        self.agent_id = agent_id
        self.session_id = session_id
        self.file_id = file_id
        self.name = name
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
        if self.source is not None:
            result['source'] = self.source
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.name is not None:
            result['name'] = self.name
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
        :rtype: QueryFileListRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('pageNo') is not None:
            self.page_no = m.get('pageNo')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self
