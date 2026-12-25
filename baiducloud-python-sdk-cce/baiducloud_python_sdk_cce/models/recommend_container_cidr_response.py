"""
Response model for RecommendContainerCIDRResponse.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class RecommendContainerCIDRResponse(BceResponse):
    """
    RecommendContainerCIDRResponse
    """

    def __init__(
        self,
        err_msg=None,
        is_success=None,
        recommended_container_cidrs=None,
        recommended_container_cidripv6s=None,
        request_id=None,
    ):
        """
        Initialize RecommendContainerCIDRResponse response.

        :param err_msg: 错误信息。
        :type err_msg: str (optional)

        :param is_success: 请求是否成功。
        :type is_success: bool (optional)

        :param recommended_container_cidrs: 字符串列表，元素类型为 String。推荐容器网段。
        :type recommended_container_cidrs: List[str] (optional)

        :param recommended_container_cidripv6s: 字符串列表，元素类型为 String。推荐容器网段 IPv6。
        :type recommended_container_cidripv6s: List[str] (optional)

        :param request_id: 请求 ID，用于问题定位。
        :type request_id: str (optional)
        """
        super().__init__()
        self.err_msg = err_msg
        self.is_success = is_success
        self.recommended_container_cidrs = recommended_container_cidrs
        self.recommended_container_cidripv6s = recommended_container_cidripv6s
        self.request_id = request_id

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
        if self.err_msg is not None:
            result['errMsg'] = self.err_msg
        if self.is_success is not None:
            result['isSuccess'] = self.is_success
        if self.recommended_container_cidrs is not None:
            result['recommendedContainerCIDRs'] = self.recommended_container_cidrs
        if self.recommended_container_cidripv6s is not None:
            result['recommendedContainerCIDRIPv6s'] = self.recommended_container_cidripv6s
        if self.request_id is not None:
            result['requestID'] = self.request_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: RecommendContainerCIDRResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('errMsg') is not None:
            self.err_msg = m.get('errMsg')
        if m.get('isSuccess') is not None:
            self.is_success = m.get('isSuccess')
        if m.get('recommendedContainerCIDRs') is not None:
            self.recommended_container_cidrs = m.get('recommendedContainerCIDRs')
        if m.get('recommendedContainerCIDRIPv6s') is not None:
            self.recommended_container_cidripv6s = m.get('recommendedContainerCIDRIPv6s')
        if m.get('requestID') is not None:
            self.request_id = m.get('requestID')
        return self
