"""
Request entity for UpdateFunctionConfigRequest information.
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel
from baiducloud_python_sdk_cfc.models.environment import Environment
from baiducloud_python_sdk_cfc.models.vpc_config import VpcConfig


class UpdateFunctionConfigRequest(AbstractModel):
    """
    Request entity for UpdateFunctionConfigRequest operation.

    This class encapsulates all parameters for the API request.
    """

    def __init__(
        self,
        function_name,
        qualifier=None,
        version=None,
        runtime=None,
        description=None,
        handler=None,
        memory_size=None,
        timeout=None,
        environment=None,
        role=None,
        log_type=None,
        log_bos_dir=None,
        bls_log_set=None,
        dead_letter_topic=None,
        vpc_config=None,
        pod_concurrent_quota=None,
        service_name=None,
    ):
        """
        Initialize UpdateFunctionConfigRequest request entity.

        :param function_name: function_name parameter
        :type function_name: str (required)

        :param qualifier: qualifier parameter
        :type qualifier: str (optional)

        :param version: 函数版本，须与 URL 指定的版本一致。
        :type version: str (optional)

        :param runtime: 更换后的运行时，须使用当前地域支持的版本。
        :type runtime: str (optional)

        :param description: 函数描述，最多 255 个字符。
        :type description: str (optional)

        :param handler: 函数入口，例如 index.handler，最长 128 个字符。
        :type handler: str (optional)

        :param memory_size: 运行内存，单位为 MB。最小为 128，须为 128 的整数倍，上限由运行时和账号配额决定。
        :type memory_size: int (optional)

        :param timeout: 执行超时时间，单位为秒，最小为 1。上限取决于运行环境和账号配额。
        :type timeout: int (optional)

        :param environment: environment parameter
        :type environment: Environment (optional)

        :param role: 执行角色，最长 64 个字符。
        :type role: str (optional)

        :param log_type: 日志输出类型，可取 none、bos、bls、kafka 或 fluentd_kafka。
        :type log_type: str (optional)

        :param log_bos_dir: 日志输出位置。使用 BOS 时须以 bos:// 开头，使用 Kafka 时须包含 topic=。
        :type log_bos_dir: str (optional)

        :param bls_log_set: 使用 BLS 时指定的日志集。
        :type bls_log_set: str (optional)

        :param dead_letter_topic: 异步调用的死信主题。
        :type dead_letter_topic: str (optional)

        :param vpc_config: vpc_config parameter
        :type vpc_config: VpcConfig (optional)

        :param pod_concurrent_quota: 单个实例允许的并发执行数。
        :type pod_concurrent_quota: int (optional)

        :param service_name: 函数所属服务的名称。
        :type service_name: str (optional)
        """
        super().__init__()
        self.function_name = function_name
        self.qualifier = qualifier
        self.version = version
        self.runtime = runtime
        self.description = description
        self.handler = handler
        self.memory_size = memory_size
        self.timeout = timeout
        self.environment = environment
        self.role = role
        self.log_type = log_type
        self.log_bos_dir = log_bos_dir
        self.bls_log_set = bls_log_set
        self.dead_letter_topic = dead_letter_topic
        self.vpc_config = vpc_config
        self.pod_concurrent_quota = pod_concurrent_quota
        self.service_name = service_name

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
        if self.version is not None:
            result['Version'] = self.version
        if self.runtime is not None:
            result['Runtime'] = self.runtime
        if self.description is not None:
            result['Description'] = self.description
        if self.handler is not None:
            result['Handler'] = self.handler
        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size
        if self.timeout is not None:
            result['Timeout'] = self.timeout
        if self.environment is not None:
            result['Environment'] = self.environment.to_dict()
        if self.role is not None:
            result['Role'] = self.role
        if self.log_type is not None:
            result['LogType'] = self.log_type
        if self.log_bos_dir is not None:
            result['LogBosDir'] = self.log_bos_dir
        if self.bls_log_set is not None:
            result['BlsLogSet'] = self.bls_log_set
        if self.dead_letter_topic is not None:
            result['DeadLetterTopic'] = self.dead_letter_topic
        if self.vpc_config is not None:
            result['VpcConfig'] = self.vpc_config.to_dict()
        if self.pod_concurrent_quota is not None:
            result['PodConcurrentQuota'] = self.pod_concurrent_quota
        if self.service_name is not None:
            result['ServiceName'] = self.service_name
        return result

    def from_dict(self, m):
        """
        Populate the request entity from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing request data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: UpdateFunctionConfigRequest

        :raises TypeError: If input is not a dictionary or field type mismatch
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')
        if m.get('Qualifier') is not None:
            self.qualifier = m.get('Qualifier')
        if m.get('Version') is not None:
            self.version = m.get('Version')
        if m.get('Runtime') is not None:
            self.runtime = m.get('Runtime')
        if m.get('Description') is not None:
            self.description = m.get('Description')
        if m.get('Handler') is not None:
            self.handler = m.get('Handler')
        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')
        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')
        if m.get('Environment') is not None:
            self.environment = Environment().from_dict(m.get('Environment'))
        if m.get('Role') is not None:
            self.role = m.get('Role')
        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')
        if m.get('LogBosDir') is not None:
            self.log_bos_dir = m.get('LogBosDir')
        if m.get('BlsLogSet') is not None:
            self.bls_log_set = m.get('BlsLogSet')
        if m.get('DeadLetterTopic') is not None:
            self.dead_letter_topic = m.get('DeadLetterTopic')
        if m.get('VpcConfig') is not None:
            self.vpc_config = VpcConfig().from_dict(m.get('VpcConfig'))
        if m.get('PodConcurrentQuota') is not None:
            self.pod_concurrent_quota = m.get('PodConcurrentQuota')
        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')
        return self
