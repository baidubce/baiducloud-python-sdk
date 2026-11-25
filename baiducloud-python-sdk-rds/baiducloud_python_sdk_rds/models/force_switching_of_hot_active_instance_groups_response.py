"""
Request entity for ForceSwitchingOfHotActiveInstanceGroupsResponse information.
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class ForceSwitchingOfHotActiveInstanceGroupsResponse(BceResponse):
    """
    ForceSwitchingOfHotActiveInstanceGroupsResponse
    """

    def __init__(self, behind_master=None):
        """
        Initialize ForceSwitchingOfHotActiveInstanceGroupsResponse response.

        :param behind_master: 切换时备库延迟
        :type behind_master: int (optional)
        """
        super().__init__()
        self.behind_master = behind_master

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
        if self.behind_master is not None:
            result['behindMaster'] = self.behind_master
        return result

    def from_dict(self, m):
        """
        Populate the response instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing response data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ForceSwitchingOfHotActiveInstanceGroupsResponse

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('behindMaster') is not None:
            self.behind_master = m.get('behindMaster')
        return self
