from io import BytesIO
import unittest
from urllib.error import HTTPError
from unittest.mock import Mock

from comprobar_bancos import comprobar, SinRedireccion


class BancosTest(unittest.TestCase):
    def test_busquedas(self):
        for p, field in [('pixabay','hits'),('pexels','videos')]:
            abrir = Mock(return_value=BytesIO(('{"'+field+'":[{"id":123}]}').encode()))
            ok, msg = comprobar(p, 'ejemplo-ficticio', abrir)
            self.assertTrue(ok)
            self.assertNotIn('ejemplo-ficticio',msg)
            req = abrir.call_args.args[0]
            self.assertEqual('key=' in req.full_url,p=='pixabay')
            self.assertEqual(req.has_header('Authorization'),p=='pexels')

    def test_errores(self):
        for code in (400,401,403,429,503):
            error = HTTPError('privado',code,'privado',{},None)
            ok,msg = comprobar('pixabay','privado', Mock(side_effect=error))
            self.assertFalse(ok)
            self.assertNotIn('privado',msg)
        abrir=Mock()
        self.assertFalse(comprobar('pexels','',abrir)[0])
        abrir.assert_not_called()
        self.assertIsNone(SinRedireccion().redirect_request(None,None,302,'',{},'https://example.org'))
