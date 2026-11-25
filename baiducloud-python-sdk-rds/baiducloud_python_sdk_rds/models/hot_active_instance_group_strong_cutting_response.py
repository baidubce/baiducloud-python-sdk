"""
HotActiveInstanceGroupStrongCuttingResponse information
"""

from baiducloud_python_sdk_core.bce_response import BceResponse


class HotActiveInstanceGroupStrongCuttingResponse(BceResponse):
    """
    HotActiveInstanceGroupStrongCuttingResponse
    """

    def __init__(self, behind_master=None):
        """
        Initialize HotActiveInstanceGroupStrongCuttingResponse instance.

        :param behind_master: 切换时备库延迟
        :type behind_master: int (optional)
        """
        super().__init__()
        self.behind_master = behind_master

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        Includes metadata from the parent BceResponse class.

        :return: Dictionary representation of the model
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
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: HotActiveInstanceGroupStrongCuttingResponse

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('behindMaster') is not None:
            self.behind_master = m.get('behindMaster')
        return self
