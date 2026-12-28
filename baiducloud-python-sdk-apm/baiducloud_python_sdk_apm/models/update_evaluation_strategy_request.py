"""
Request entity for UpdateEvaluationStrategyRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.datasource import Datasource


class UpdateEvaluationStrategyRequest(AbstractModel):
    """
    Request entity for UpdateEvaluationStrategyRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, id, datasource):
        """
        Initialize UpdateEvaluationStrategyRequest request entity.

        :param id: 评估策略 ID。
        :type id: str (required)

        :param datasource: datasource parameter
        :type datasource: Datasource (required)
        """
        super().__init__()
        self.id = id
        self.datasource = datasource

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
        if self.id is not None:
            result['id'] = self.id
        if self.datasource is not None:
            result['datasource'] = self.datasource.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateEvaluationStrategyRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('datasource') is not None:
            self.datasource = Datasource().from_dict(m.get('datasource'))
        return self
