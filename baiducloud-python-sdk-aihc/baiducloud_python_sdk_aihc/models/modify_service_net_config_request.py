"""
Request entity for ModifyServiceNetConfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModifyServiceNetConfigRequest(AbstractModel):
    """
    Request entity for ModifyServiceNetConfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, service_id, public_access, eip=None):
        """
        Initialize ModifyServiceNetConfigRequest request entity.

        :param service_id: service_id parameter
        :type service_id: str (required)

        :param public_access: public_access parameter
        :type public_access: bool (required)

        :param eip: eip parameter
        :type eip: str (optional)
        """
        super().__init__()
        self.service_id = service_id
        self.public_access = public_access
        self.eip = eip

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
        :rtype: ModifyServiceNetConfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')
        if m.get('publicAccess') is not None:
            self.public_access = m.get('publicAccess')
        if m.get('eip') is not None:
            self.eip = m.get('eip')
        return self
