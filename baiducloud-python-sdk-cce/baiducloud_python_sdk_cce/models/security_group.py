"""
SecurityGroup information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class SecurityGroup(AbstractModel):
    """
    SecurityGroup
    """

    def __init__(
        self,
        custom_security_groups=None,
        enable_cce_required_security_group=None,
        enable_cce_optional_security_group=None,
    ):
        """
        Initialize SecurityGroup instance.

        :param custom_security_groups: 用户指定的安全组，将被绑定到节点上
        :type custom_security_groups: str (optional)

        :param enable_cce_required_security_group: 是否绑定 CCE 默认安全组到节点上
        :type enable_cce_required_security_group: bool (optional)

        :param enable_cce_optional_security_group: 是否绑定 CCE 可选安全组到节点上
        :type enable_cce_optional_security_group: bool (optional)
        """
        super().__init__()
        self.custom_security_groups = custom_security_groups
        self.enable_cce_required_security_group = enable_cce_required_security_group
        self.enable_cce_optional_security_group = enable_cce_optional_security_group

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
        if self.custom_security_groups is not None:
            result['customSecurityGroups'] = self.custom_security_groups
        if self.enable_cce_required_security_group is not None:
            result['enableCCERequiredSecurityGroup'] = self.enable_cce_required_security_group
        if self.enable_cce_optional_security_group is not None:
            result['enableCCEOptionalSecurityGroup'] = self.enable_cce_optional_security_group
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: SecurityGroup

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('customSecurityGroups') is not None:
            self.custom_security_groups = m.get('customSecurityGroups')
        if m.get('enableCCERequiredSecurityGroup') is not None:
            self.enable_cce_required_security_group = m.get('enableCCERequiredSecurityGroup')
        if m.get('enableCCEOptionalSecurityGroup') is not None:
            self.enable_cce_optional_security_group = m.get('enableCCEOptionalSecurityGroup')
        return self
