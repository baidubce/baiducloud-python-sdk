"""
UltraServerOption information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class UltraServerOption(AbstractModel):
    """
    UltraServerOption
    """

    def __init__(self, ultra_server_id=None):
        """
        Initialize UltraServerOption instance.

        :param ultra_server_id: 超节点ID
        :type ultra_server_id: str (optional)
        """
        super().__init__()
        self.ultra_server_id = ultra_server_id

    def to_dict(self):
        """
        Convert the model instance to a dictionary representation.

        Nested model objects are recursively converted to dictionaries.

        :return: Dictionary representation of the model
        :rtype: dict
        """
        _map = super().to_dict()
        if _map is not None:
            return _map
        result = dict()
        if self.ultra_server_id is not None:
            result['ultraServerID'] = self.ultra_server_id
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UltraServerOption

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('ultraServerID') is not None:
            self.ultra_server_id = m.get('ultraServerID')
        return self
