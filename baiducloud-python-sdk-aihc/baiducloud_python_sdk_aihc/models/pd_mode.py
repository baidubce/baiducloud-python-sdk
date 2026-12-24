"""
PDMode information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class PDMode(AbstractModel):
    """
    PDMode
    """

    def __init__(self, enable=None, arch=None, role=None):
        """
        Initialize PDMode instance.

        :param enable: 选填。是否启用PD模式，默认false
        :type enable: bool (optional)

        :param arch: 开启时填写，当前支持ic-aiak，且不支持自运维资源池
        :type arch: str (optional)

        :param role: 开启时填写，prefill或decode
        :type role: str (optional)
        """
        super().__init__()
        self.enable = enable
        self.arch = arch
        self.role = role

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
        if self.enable is not None:
            result['enable'] = self.enable
        if self.arch is not None:
            result['arch'] = self.arch
        if self.role is not None:
            result['role'] = self.role
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: PDMode

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('arch') is not None:
            self.arch = m.get('arch')
        if m.get('role') is not None:
            self.role = m.get('role')
        return self
