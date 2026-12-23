"""
Response model for ListSecretsResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ListSecretsResponse(BceResponse):
    """
    ListSecretsResponse
    """

    def __init__(
        self,
        page_number=None,
        page_size=None,
        total_count=None,
        secrets_list=None,
    ):
        """
        Initialize ListSecretsResponse response.

        :param page_number: 返回页号，对应请求中的 `pageNo`。
        :type page_number: int (optional)

        :param page_size: 页面大小。
        :type page_size: int (optional)

        :param total_count: 凭据总数。
        :type total_count: int (optional)

        :param secrets_list: 凭据列表，元素为包含 SecretId、SecretName 等字段的字典。
        :type secrets_list: List[dict] (optional)
        """
        super().__init__()
        self.page_number = page_number
        self.page_size = page_size
        self.total_count = total_count
        self.secrets_list = secrets_list

    def to_dict(self):
        """
        Convert the response instance to a dictionary representation.

        Includes metadata from the parent BceResponse class.
        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the response
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.metadata is not None:
            result['metadata'] = dict(self.metadata)
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        if self.secrets_list is not None:
            result['secretsList'] = self.secrets_list
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ListSecretsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        if m.get('secretsList') is not None:
            self.secrets_list = m.get('secretsList')
        return self
