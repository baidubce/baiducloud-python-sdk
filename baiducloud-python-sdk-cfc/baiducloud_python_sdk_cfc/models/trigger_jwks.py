"""
TriggerJwks information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_cfc.models.trigger_jwk import TriggerJwk


class TriggerJwks(AbstractModel):
    """
    TriggerJwks
    """

    def __init__(self, keys=None):
        """
        Initialize TriggerJwks instance.

        :param keys: 验证密钥列表，至少一项。
        :type keys: List[TriggerJwk] (optional)
        """
        super().__init__()
        self.keys = keys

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
        if self.keys is not None:
            result['keys'] = [i.to_dict() for i in self.keys]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TriggerJwks

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('keys') is not None:
            self.keys = [TriggerJwk().from_dict(i) for i in m.get('keys')]
        return self
