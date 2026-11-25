"""
Request entity for TurnOnOrOffThePublicNetworkRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TurnOnOrOffThePublicNetworkRequest(AbstractModel):
    """
    Request entity for TurnOnOrOffThePublicNetworkRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, source_app_id, ro_group_id, publicly_accessible):
        """
        Initialize TurnOnOrOffThePublicNetworkRequest request entity.

        :param source_app_id: source_app_id parameter
        :type source_app_id: str (required)

        :param ro_group_id: ro_group_id parameter
        :type ro_group_id: str (required)

        :param publicly_accessible: 是否开启状态，true：开启，false：关闭
        :type publicly_accessible: bool (required)
        """
        super().__init__()
        self.source_app_id = source_app_id
        self.ro_group_id = ro_group_id
        self.publicly_accessible = publicly_accessible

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
        if self.publicly_accessible is not None:
            result['publiclyAccessible'] = self.publicly_accessible
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TurnOnOrOffThePublicNetworkRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('sourceAppId') is not None:
            self.source_app_id = m.get('sourceAppId')
        if m.get('roGroupId') is not None:
            self.ro_group_id = m.get('roGroupId')
        if m.get('publiclyAccessible') is not None:
            self.publicly_accessible = m.get('publiclyAccessible')
        return self
