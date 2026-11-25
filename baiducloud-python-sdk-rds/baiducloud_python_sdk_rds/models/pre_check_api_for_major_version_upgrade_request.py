"""
Request entity for PreCheckApiForMajorVersionUpgradeRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PreCheckApiForMajorVersionUpgradeRequest(AbstractModel):
    """
    Request entity for PreCheckApiForMajorVersionUpgradeRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, check_type):
        """
        Initialize PreCheckApiForMajorVersionUpgradeRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param check_type: check_type parameter
        :type check_type: str (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.check_type = check_type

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PreCheckApiForMajorVersionUpgradeRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('checkType') is not None:
            self.check_type = m.get('checkType')
        return self
