"""
VarSummary information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_bls.models.var_distribution import VarDistribution


class VarSummary(AbstractModel):
    """
    VarSummary
    """

    def __init__(self, vars=None):
        """
        Initialize VarSummary instance.

        :param vars: 按模板中变量位从左到右排列，每个变量位一项
        :type vars: List[VarDistribution] (optional)
        """
        super().__init__()
        self.vars = vars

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
        if self.vars is not None:
            result['vars'] = [i.to_dict() for i in self.vars]
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: VarSummary

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('vars') is not None:
            self.vars = [VarDistribution().from_dict(i) for i in m.get('vars')]
        return self
