"""
Request entity for DownloadFileRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DownloadFileRequest(AbstractModel):
    """
    Request entity for DownloadFileRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, file_id):
        """
        Initialize DownloadFileRequest request entity.

        :param file_id: 文件 ID。
        :type file_id: str (required)
        """
        super().__init__()
        self.file_id = file_id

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
        if self.file_id is not None:
            result['fileId'] = self.file_id
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DownloadFileRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        return self
