"""
Request entity for ModifySecurityGroupBindOrUnbindRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class ModifySecurityGroupBindOrUnbindRequest(AbstractModel):
    """
    Request entity for ModifySecurityGroupBindOrUnbindRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, instance_id, action, security_group_ids):
        """
        Initialize ModifySecurityGroupBindOrUnbindRequest request entity.

        :param instance_id: instance_id parameter
        :type instance_id: str (required)

        :param action: 操作类型：`bind` 表示绑定，`unbind` 表示解绑。
        :type action: str (required)

        :param security_group_ids: 安全组 ID 列表，不能为空。
        :type security_group_ids: List[str] (required)
        """
        super().__init__()
        self.instance_id = instance_id
        self.action = action
        self.security_group_ids = security_group_ids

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
        if self.action is not None:
            result['action'] = self.action
        if self.security_group_ids is not None:
            result['securityGroupIds'] = self.security_group_ids
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: ModifySecurityGroupBindOrUnbindRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('securityGroupIds') is not None:
            self.security_group_ids = m.get('securityGroupIds')
        return self
