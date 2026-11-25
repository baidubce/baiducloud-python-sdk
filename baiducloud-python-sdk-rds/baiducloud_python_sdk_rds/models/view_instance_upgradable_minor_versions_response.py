"""
Request entity for ViewInstanceUpgradableMinorVersionsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse
from baiducloud_python_sdk_rds.models.rds_minor_version_list import RdsMinorVersionList


class ViewInstanceUpgradableMinorVersionsResponse(BceResponse):
    """
    ViewInstanceUpgradableMinorVersionsResponse
    """

    def __init__(self, rds_minor_version_list=None):
        """
        Initialize ViewInstanceUpgradableMinorVersionsResponse response.

        :param rds_minor_version_list: 实例可升级的小版本列表信息
        :type rds_minor_version_list: List[RdsMinorVersionList] (optional)
        """
        super().__init__()
        self.rds_minor_version_list = rds_minor_version_list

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
        if self.rds_minor_version_list is not None:
            result['rdsMinorVersionList'] = [i.to_dict() for i in self.rds_minor_version_list]
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ViewInstanceUpgradableMinorVersionsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('rdsMinorVersionList') is not None:
            self.rds_minor_version_list = [RdsMinorVersionList().from_dict(i) for i in m.get('rdsMinorVersionList')]
        return self
