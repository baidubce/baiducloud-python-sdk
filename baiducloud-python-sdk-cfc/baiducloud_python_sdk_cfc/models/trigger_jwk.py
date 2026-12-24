"""
TriggerJwk information
"""

from baiducloud_python_sdk_core.abstract_model import AbstractModel


class TriggerJwk(AbstractModel):
    """
    TriggerJwk
    """

    def __init__(self, kty=None, kid=None, alg=None, use=None, n=None, e=None, crv=None, x=None, y=None, k=None):
        """
        Initialize TriggerJwk instance.

        :param kty: 密钥类型。
        :type kty: str (optional)

        :param kid: 密钥标识。
        :type kid: str (optional)

        :param alg: 对应的签名算法。
        :type alg: str (optional)

        :param use: 密钥用途。
        :type use: str (optional)

        :param n: RSA 模数。
        :type n: str (optional)

        :param e: RSA 公钥指数。
        :type e: str (optional)

        :param crv: 曲线名称。
        :type crv: str (optional)

        :param x: 公钥的横坐标。
        :type x: str (optional)

        :param y: 公钥的纵坐标。
        :type y: str (optional)

        :param k: 对称密钥材料，须按敏感信息保护。
        :type k: str (optional)
        """
        super().__init__()
        self.kty = kty
        self.kid = kid
        self.alg = alg
        self.use = use
        self.n = n
        self.e = e
        self.crv = crv
        self.x = x
        self.y = y
        self.k = k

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
        if self.kty is not None:
            result['kty'] = self.kty
        if self.kid is not None:
            result['kid'] = self.kid
        if self.alg is not None:
            result['alg'] = self.alg
        if self.use is not None:
            result['use'] = self.use
        if self.n is not None:
            result['n'] = self.n
        if self.e is not None:
            result['e'] = self.e
        if self.crv is not None:
            result['crv'] = self.crv
        if self.x is not None:
            result['x'] = self.x
        if self.y is not None:
            result['y'] = self.y
        if self.k is not None:
            result['k'] = self.k
        return result

    def from_dict(self, m):
        """
        Populate the model instance from a dictionary.

        Nested dictionaries are recursively converted to model objects.

        :param m: Dictionary containing model data
        :type m: dict

        :return: Self reference for method chaining
        :rtype: TriggerJwk

        :raises TypeError: If input is not a dictionary type
        :raises ValueError: If nested model conversion fails
        """
        m = m or dict()
        if m.get('kty') is not None:
            self.kty = m.get('kty')
        if m.get('kid') is not None:
            self.kid = m.get('kid')
        if m.get('alg') is not None:
            self.alg = m.get('alg')
        if m.get('use') is not None:
            self.use = m.get('use')
        if m.get('n') is not None:
            self.n = m.get('n')
        if m.get('e') is not None:
            self.e = m.get('e')
        if m.get('crv') is not None:
            self.crv = m.get('crv')
        if m.get('x') is not None:
            self.x = m.get('x')
        if m.get('y') is not None:
            self.y = m.get('y')
        if m.get('k') is not None:
            self.k = m.get('k')
        return self
