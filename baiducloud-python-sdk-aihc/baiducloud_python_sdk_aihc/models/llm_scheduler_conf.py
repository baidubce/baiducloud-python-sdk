"""
LlmSchedulerConf information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.sched_res_spec import SchedResSpec

from baiducloud_python_sdk_aihc.models.pd_sched_policy import PdSchedPolicy


class LlmSchedulerConf(AbstractModel):
    """
    LlmSchedulerConf
    """

    def __init__(self, enable=None, replicas=None, resource_spec=None, policy=None, pd_policy=None, infer_engine=None):
        """
        Initialize LlmSchedulerConf instance.

        :param enable: 选填。是否启用调度器，默认false。只有为true时才校验下面的字段
        :type enable: bool (optional)

        :param replicas: 条件必填。启用时必填，副本数，必须大于等于1
        :type replicas: int (optional)

        :param resource_spec: resource_spec attribute
        :type resource_spec: SchedResSpec (optional)

        :param policy: policy attribute
        :type policy: str (optional)

        :param pd_policy: pd_policy attribute
        :type pd_policy: PdSchedPolicy (optional)

        :param infer_engine: 选填。推理引擎，PD场景建议sglang；基础校验不强制为单一引擎
        :type infer_engine: str (optional)
        """
        super().__init__()
        self.enable = enable
        self.replicas = replicas
        self.resource_spec = resource_spec
        self.policy = policy
        self.pd_policy = pd_policy
        self.infer_engine = infer_engine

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
        if self.replicas is not None:
            result['replicas'] = self.replicas
        if self.resource_spec is not None:
            result['resourceSpec'] = self.resource_spec.to_dict()
        if self.policy is not None:
            result['policy'] = self.policy
        if self.pd_policy is not None:
            result['pdPolicy'] = self.pd_policy.to_dict()
        if self.infer_engine is not None:
            result['inferEngine'] = self.infer_engine
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: LlmSchedulerConf

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')
        if m.get('replicas') is not None:
            self.replicas = m.get('replicas')
        if m.get('resourceSpec') is not None:
            self.resource_spec = SchedResSpec().from_dict(m.get('resourceSpec'))
        if m.get('policy') is not None:
            self.policy = m.get('policy')
        if m.get('pdPolicy') is not None:
            self.pd_policy = PdSchedPolicy().from_dict(m.get('pdPolicy'))
        if m.get('inferEngine') is not None:
            self.infer_engine = m.get('inferEngine')
        return self
