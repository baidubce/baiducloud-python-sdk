"""
PdSchedPolicy information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PdSchedPolicy(AbstractModel):
    """
    PdSchedPolicy
    """

    def __init__(self, prefill_policy=None, decode_policy=None):
        """
        Initialize PdSchedPolicy instance.

        :param prefill_policy: prefill_policy attribute
        :type prefill_policy: str (optional)

        :param decode_policy: 选填。decode的调度策略，可选random、round_robin、prefix_aware
        :type decode_policy: str (optional)
        """
        super().__init__()
        self.prefill_policy = prefill_policy
        self.decode_policy = decode_policy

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
        if self.prefill_policy is not None:
            result['prefillPolicy'] = self.prefill_policy
        if self.decode_policy is not None:
            result['decodePolicy'] = self.decode_policy
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PdSchedPolicy

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('prefillPolicy') is not None:
            self.prefill_policy = m.get('prefillPolicy')
        if m.get('decodePolicy') is not None:
            self.decode_policy = m.get('decodePolicy')
        return self
