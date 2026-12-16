"""
Request entity for QueryTheWhitelistGroupingListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryTheWhitelistGroupingListResponse(BceResponse):
    """
    QueryTheWhitelistGroupingListResponse
    """

    def __init__(
        self,
        result=None,
        result_groups=None,
        result_groups_uuid=None,
        result_groups_name=None,
        result_groups_status=None,
        result_groups_ips=None,
    ):
        """
        Initialize QueryTheWhitelistGroupingListResponse response.

        :param result: 白名单分组查询结果。
        :type result: object (optional)

        :param result_groups: 分组列表。
        :type result_groups: List[object] (optional)

        :param result_groups_uuid: 分组唯一标识。
        :type result_groups_uuid: str (optional)

        :param result_groups_name: 分组名称。
        :type result_groups_name: str (optional)

        :param result_groups_status: 分组状态。
        :type result_groups_status: str (optional)

        :param result_groups_ips: 分组 IP 列表。
        :type result_groups_ips: List[str] (optional)
        """
        super().__init__()
        self.result = result
        self.result_groups = result_groups
        self.result_groups_uuid = result_groups_uuid
        self.result_groups_name = result_groups_name
        self.result_groups_status = result_groups_status
        self.result_groups_ips = result_groups_ips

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
        if self.result is not None:
            result['result'] = self.result
        if self.result_groups is not None:
            result['result.groups'] = self.result_groups
        if self.result_groups_uuid is not None:
            result['result.groups[].uuid'] = self.result_groups_uuid
        if self.result_groups_name is not None:
            result['result.groups[].name'] = self.result_groups_name
        if self.result_groups_status is not None:
            result['result.groups[].status'] = self.result_groups_status
        if self.result_groups_ips is not None:
            result['result.groups[].ips'] = self.result_groups_ips
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryTheWhitelistGroupingListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('result.groups') is not None:
            self.result_groups = m.get('result.groups')
        if m.get('result.groups[].uuid') is not None:
            self.result_groups_uuid = m.get('result.groups[].uuid')
        if m.get('result.groups[].name') is not None:
            self.result_groups_name = m.get('result.groups[].name')
        if m.get('result.groups[].status') is not None:
            self.result_groups_status = m.get('result.groups[].status')
        if m.get('result.groups[].ips') is not None:
            self.result_groups_ips = m.get('result.groups[].ips')
        return self
