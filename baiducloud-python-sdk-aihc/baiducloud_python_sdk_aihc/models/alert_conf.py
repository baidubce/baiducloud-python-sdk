"""
AlertConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.ins_pending_alert_conf import InsPendingAlertConf


class AlertConf(AbstractModel):
    """
    AlertConf
    """

    def __init__(self, notify_rule_id=None, ins_pending_alert=None):
        """
        Initialize AlertConf instance.

        :param notify_rule_id: 选填。通知规则ID
        :type notify_rule_id: str (optional)

        :param ins_pending_alert: ins_pending_alert attribute
        :type ins_pending_alert: InsPendingAlertConf (optional)
        """
        super().__init__()
        self.notify_rule_id = notify_rule_id
        self.ins_pending_alert = ins_pending_alert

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
        if self.notify_rule_id is not None:
            result['notifyRuleId'] = self.notify_rule_id
        if self.ins_pending_alert is not None:
            result['insPendingAlert'] = self.ins_pending_alert.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: AlertConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('notifyRuleId') is not None:
            self.notify_rule_id = m.get('notifyRuleId')
        if m.get('insPendingAlert') is not None:
            self.ins_pending_alert = InsPendingAlertConf().from_dict(m.get('insPendingAlert'))
        return self
