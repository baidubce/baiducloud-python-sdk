"""
Request entity for MinorVersionUpgradeResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class MinorVersionUpgradeResponse(BceResponse):
    """
    MinorVersionUpgradeResponse
    """

    def __init__(self, cur_version=None, tar_version=None):
        """
        Initialize MinorVersionUpgradeResponse response.

        :param cur_version: 当前数据库小版本。
        :type cur_version: str (optional)

        :param tar_version: 升级目标数据库小版本。
        :type tar_version: str (optional)
        """
        super().__init__()
        self.cur_version = cur_version
        self.tar_version = tar_version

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
        if self.cur_version is not None:
            result['curVersion'] = self.cur_version
        if self.tar_version is not None:
            result['tarVersion'] = self.tar_version
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: MinorVersionUpgradeResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('curVersion') is not None:
            self.cur_version = m.get('curVersion')
        if m.get('tarVersion') is not None:
            self.tar_version = m.get('tarVersion')
        return self
