"""
DataSetConfig information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel

from baiducloud_python_sdk_aihc.models.pfs_config import PFSConfig

from baiducloud_python_sdk_aihc.models.bos_config import BOSConfig

from baiducloud_python_sdk_aihc.models.pfsl3_config import PFSL3Config


class DataSetConfig(AbstractModel):
    """
    DataSetConfig
    """

    def __init__(
        self, dataset_id=None, version_id=None, source=None, storage_type=None, pfs=None, bos=None, pfsl3=None
    ):
        """
        Initialize DataSetConfig instance.

        :param dataset_id: 必填。数据集ID
        :type dataset_id: str (optional)

        :param version_id: 必填。数据集版本ID，即数据集详情中的latestVersionId
        :type version_id: str (optional)

        :param source: source attribute
        :type source: str (optional)

        :param storage_type: 必填。当前OpenAPI支持pfs、bos、pfsl3，并需填写对应底层配置
        :type storage_type: str (optional)

        :param pfs: pfs attribute
        :type pfs: PFSConfig (optional)

        :param bos: bos attribute
        :type bos: BOSConfig (optional)

        :param pfsl3: pfsl3 attribute
        :type pfsl3: PFSL3Config (optional)
        """
        super().__init__()
        self.dataset_id = dataset_id
        self.version_id = version_id
        self.source = source
        self.storage_type = storage_type
        self.pfs = pfs
        self.bos = bos
        self.pfsl3 = pfsl3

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
        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id
        if self.version_id is not None:
            result['versionId'] = self.version_id
        if self.source is not None:
            result['source'] = self.source
        if self.storage_type is not None:
            result['storageType'] = self.storage_type
        if self.pfs is not None:
            result['pfs'] = self.pfs.to_dict()
        if self.bos is not None:
            result['bos'] = self.bos.to_dict()
        if self.pfsl3 is not None:
            result['pfsl3'] = self.pfsl3.to_dict()
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: DataSetConfig

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')
        if m.get('pfs') is not None:
            self.pfs = PFSConfig().from_dict(m.get('pfs'))
        if m.get('bos') is not None:
            self.bos = BOSConfig().from_dict(m.get('bos'))
        if m.get('pfsl3') is not None:
            self.pfsl3 = PFSL3Config().from_dict(m.get('pfsl3'))
        return self
