import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
import vaultcheck
class T(unittest.TestCase):
 def test_module(self):self.assertTrue(hasattr(vaultcheck,'main'))
if __name__=='__main__':unittest.main()
