"""
Request entity for CreateMirrorSessionResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class CreateMirrorSessionResponse(BceResponse):
    """
    CreateMirrorSessionResponse
    """

    def __init__(self, traffic_mirror_session_id=None):
        """
        Initialize CreateMirrorSessionResponse response.

        :param traffic_mirror_session_id: 流量镜像会话实例ID
        :type traffic_mirror_session_id: str (optional)
        """
        super().__init__()
        self.traffic_mirror_session_id = traffic_mirror_session_id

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
        if self.traffic_mirror_session_id is not None:
            result['trafficMirrorSessionId'] = self.traffic_mirror_session_id
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateMirrorSessionResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('trafficMirrorSessionId') is not None:
            self.traffic_mirror_session_id = m.get('trafficMirrorSessionId')
        return self
