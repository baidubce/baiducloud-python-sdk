"""
InspectionConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class InspectionConfig(AbstractModel):
    """
    InspectionConfig
    """

    def __init__(self, is_inspection_enabled=None, inspection_frequency=None):
        """
        Initialize InspectionConfig instance.

        :param is_inspection_enabled: 必填。是否开启自动巡检
        :type is_inspection_enabled: bool (optional)

        :param inspection_frequency: 必填。自动巡检频率
        :type inspection_frequency: str (optional)
        """
        super().__init__()
        self.is_inspection_enabled = is_inspection_enabled
        self.inspection_frequency = inspection_frequency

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
        if self.is_inspection_enabled is not None:
            result['isInspectionEnabled'] = self.is_inspection_enabled
        if self.inspection_frequency is not None:
            result['inspectionFrequency'] = self.inspection_frequency
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: InspectionConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('isInspectionEnabled') is not None:
            self.is_inspection_enabled = m.get('isInspectionEnabled')
        if m.get('inspectionFrequency') is not None:
            self.inspection_frequency = m.get('inspectionFrequency')
        return self
