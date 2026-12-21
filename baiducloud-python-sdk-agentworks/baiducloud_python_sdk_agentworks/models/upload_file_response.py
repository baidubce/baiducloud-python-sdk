"""
Request entity for UploadFileResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class UploadFileResponse(BceResponse):
    """
    UploadFileResponse
    """

    def __init__(
        self,
        file_id=None,
        name=None,
        path=None,
        source=None,
        mime_type=None,
        size_bytes=None,
        agent_id=None,
        session_id=None,
        create_time=None,
        update_time=None,
    ):
        """
        Initialize UploadFileResponse response.

        :param file_id: 文件 ID，用于建会话时挂载或作为对话附件。
        :type file_id: str (optional)

        :param name: 文件名。
        :type name: str (optional)

        :param path: Agent 产物在沙箱内的路径。上传文件此字段为空。
        :type path: str (optional)

        :param source: user_upload。
        :type source: str (optional)

        :param mime_type: MIME 类型。
        :type mime_type: str (optional)

        :param size_bytes: 文件大小。
        :type size_bytes: int (optional)

        :param agent_id: 所属 Agent，上传文件此字段为空。
        :type agent_id: str (optional)

        :param session_id: 所属会话，上传文件此字段为空。
        :type session_id: str (optional)

        :param create_time: 创建时间，RFC3339 UTC。
        :type create_time: str (optional)

        :param update_time: 更新时间，RFC3339 UTC。
        :type update_time: str (optional)
        """
        super().__init__()
        self.file_id = file_id
        self.name = name
        self.path = path
        self.source = source
        self.mime_type = mime_type
        self.size_bytes = size_bytes
        self.agent_id = agent_id
        self.session_id = session_id
        self.create_time = create_time
        self.update_time = update_time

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
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.name is not None:
            result['name'] = self.name
        if self.path is not None:
            result['path'] = self.path
        if self.source is not None:
            result['source'] = self.source
        if self.mime_type is not None:
            result['mimeType'] = self.mime_type
        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes
        if self.agent_id is not None:
            result['agentId'] = self.agent_id
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.update_time is not None:
            result['updateTime'] = self.update_time
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UploadFileResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('path') is not None:
            self.path = m.get('path')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('mimeType') is not None:
            self.mime_type = m.get('mimeType')
        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')
        return self
