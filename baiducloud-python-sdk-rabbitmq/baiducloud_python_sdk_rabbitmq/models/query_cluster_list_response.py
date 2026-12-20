"""
Request entity for QueryClusterListResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class QueryClusterListResponse(BceResponse):
    """
    QueryClusterListResponse
    """

    def __init__(self, marker=None, is_truncated=None, next_marker=None, max_keys=None, clusters=None):
        """
        Initialize QueryClusterListResponse response.

        :param marker: 请求中传入的起始集群 ID。首次查询未传入时省略。
        :type marker: str (optional)

        :param is_truncated: 是否还有下一页。`true` 表示有下一页，`false` 表示已到末页。
        :type is_truncated: bool (optional)

        :param next_marker: 下一页第一条记录的集群 ID。仅在 `isTruncated` 为 `true` 时返回。
        :type next_marker: str (optional)

        :param max_keys: 本次查询的每页数量上限。当前页实际返回数量为 `clusters` 数组长度。
        :type max_keys: int (optional)

        :param clusters: 当前页的集群列表，每个元素的字段如下表所示。
        :type clusters: List[object] (optional)
        """
        super().__init__()
        self.marker = marker
        self.is_truncated = is_truncated
        self.next_marker = next_marker
        self.max_keys = max_keys
        self.clusters = clusters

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
        if self.marker is not None:
            result['marker'] = self.marker
        if self.is_truncated is not None:
            result['isTruncated'] = self.is_truncated
        if self.next_marker is not None:
            result['nextMarker'] = self.next_marker
        if self.max_keys is not None:
            result['maxKeys'] = self.max_keys
        if self.clusters is not None:
            result['clusters'] = self.clusters
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: QueryClusterListResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')
        if m.get('isTruncated') is not None:
            self.is_truncated = m.get('isTruncated')
        if m.get('nextMarker') is not None:
            self.next_marker = m.get('nextMarker')
        if m.get('maxKeys') is not None:
            self.max_keys = m.get('maxKeys')
        if m.get('clusters') is not None:
            self.clusters = m.get('clusters')
        return self
