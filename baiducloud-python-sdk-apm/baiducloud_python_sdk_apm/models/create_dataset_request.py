"""
Request entity for CreateDatasetRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_apm.models.create_pipeline_req import CreatePipelineReq


class CreateDatasetRequest(AbstractModel):
    """
    Request entity for CreateDatasetRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, name, description=None, pipeline=None):
        """
        Initialize CreateDatasetRequest request entity.

        :param name: 数据集名称，用户下唯一，支持中英文数字，下划线。
        :type name: str (required)

        :param description: 描述，最多100字。
        :type description: str (optional)

        :param pipeline: pipeline parameter
        :type pipeline: CreatePipelineReq (optional)
        """
        super().__init__()
        self.name = name
        self.description = description
        self.pipeline = pipeline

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
        if self.name is not None:
            result['name'] = self.name
        if self.description is not None:
            result['description'] = self.description
        if self.pipeline is not None:
            result['pipeline'] = self.pipeline.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CreateDatasetRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('pipeline') is not None:
            self.pipeline = CreatePipelineReq().from_dict(m.get('pipeline'))
        return self
