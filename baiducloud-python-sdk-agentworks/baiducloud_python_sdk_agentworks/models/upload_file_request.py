"""
Request entity for UploadFileRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UploadFileRequest(AbstractModel):
    """
    Request entity for UploadFileRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, file, file_name=None, content_type=None):
        """
        Initialize UploadFileRequest request entity.

        :param file: file parameter
        :type file: bytearray (required)
        :param file_name: multipart part 的文件名，缺省 "file"
        :type file_name: str (optional)
        :param content_type: multipart part 的 Content-Type，缺省按文件名推断
        :type content_type: str (optional)
        """
        super().__init__()
        self.file = file
        self.file_name = file_name
        self.content_type = content_type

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
        if self.file is not None:
            result['file'] = self.file
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UploadFileRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('file') is not None:
            self.file = m.get('file')
        return self
