"""
Request entity for CheckPipelineDSLRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_bls.models.pipeline_object import PipelineObject
from baiducloud_python_sdk_bls.models.pipeline_object import PipelineObject


class CheckPipelineDSLRequest(AbstractModel):
    """
    Request entity for CheckPipelineDSLRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(self, dsl, dest=None, src=None):
        """
        Initialize CheckPipelineDSLRequest request entity.

        :param dsl: 数据加工语句，不能为空。多条语句用换行分隔
        :type dsl: str (required)

        :param dest: 输出目标。服务端按账号校验目标个数，非白名单账号的目标用户与当前用户不同时校验目标日志集权限；不传则跳过这两项校验
        :type dest: List[PipelineObject] (optional)

        :param src: 输入源。本接口不读取该字段，可传空数组
        :type src: List[PipelineObject] (optional)
        """
        super().__init__()
        self.dsl = dsl
        self.dest = dest
        self.src = src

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
        if self.dsl is not None:
            result['dsl'] = self.dsl
        if self.dest is not None:
            result['dest'] = [i.to_dict() for i in self.dest]
        if self.src is not None:
            result['src'] = [i.to_dict() for i in self.src]
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: CheckPipelineDSLRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('dsl') is not None:
            self.dsl = m.get('dsl')
        if m.get('dest') is not None:
            self.dest = [PipelineObject().from_dict(i) for i in m.get('dest')]
        if m.get('src') is not None:
            self.src = [PipelineObject().from_dict(i) for i in m.get('src')]
        return self
