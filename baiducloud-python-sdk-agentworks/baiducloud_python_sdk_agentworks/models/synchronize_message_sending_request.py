"""
Request entity for SynchronizeMessageSendingRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SynchronizeMessageSendingRequest(AbstractModel):
    """
    Request entity for SynchronizeMessageSendingRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, session_id, text, env_vars=None, file_ids=None):
        """
        Initialize SynchronizeMessageSendingRequest request entity.

        :param session_id: 会话 ID。
        :type session_id: str (required)

        :param text: 用户输入，不能为空。
        :type text: str (required)

        :param env_vars: 仅用于唤醒时重新注入的环境变量，RUNNING 时忽略。
        :type env_vars: Dict[str, str] (optional)

        :param file_ids: file_ids parameter
        :type file_ids: List[str] (optional)
        """
        super().__init__()
        self.session_id = session_id
        self.text = text
        self.env_vars = env_vars
        self.file_ids = file_ids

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
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        if self.text is not None:
            result['text'] = self.text
        if self.env_vars is not None:
            result['envVars'] = self.env_vars
        if self.file_ids is not None:
            result['fileIds'] = self.file_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SynchronizeMessageSendingRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        if m.get('text') is not None:
            self.text = m.get('text')
        if m.get('envVars') is not None:
            self.env_vars = m.get('envVars')
        if m.get('fileIds') is not None:
            self.file_ids = m.get('fileIds')
        return self
