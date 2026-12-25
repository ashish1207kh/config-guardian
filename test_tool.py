import unittest
from tool import parse,audit
class TestConfig(unittest.TestCase):
    def test_findings(self):
        result=audit(*parse(["DEBUG=true","COOKIE_SECURE=true","COOKIE_HTTPONLY=true"]))
        self.assertEqual([x["key"] for x in result],["DEBUG"])
    def test_duplicate_and_no_value(self):
        result=audit(*parse(["SECRET=private_demo","SECRET=another_demo"]))
        self.assertIn("SECRET",[x["key"] for x in result])
        self.assertNotIn("private_demo",str(result));self.assertNotIn("another_demo",str(result))
    def test_invalid(self):
        with self.assertRaises(ValueError): parse(["bad line"])
if __name__=="__main__": unittest.main()
