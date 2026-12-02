"""
Request entity for DescribePipelineTaskRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class DescribePipelineTaskRequest(AbstractModel):
    """
    Request entity for DescribePipelineTaskRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, pipeline_id):
        """
        Initialize DescribePipelineTaskRequest request entity.

        :param pipeline_id: pipeline_id parameter
        :type pipeline_id: str (required)
        """
        super().__init__()
        self.pipeline_id = pipeline_id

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
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DescribePipelineTaskRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('pipelineId') is not None:
            self.pipeline_id = m.get('pipelineId')
        return self
