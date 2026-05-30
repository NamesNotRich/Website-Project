import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_SingleProp(self):
        node = HTMLNode("p","This is an HTML node", None, {"href": "https://www.google.com"})
        result = node.props_to_html()
        self.assertEqual(result, ' href="https://www.google.com"')

    def test_MultipleProps(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank"}
        node = HTMLNode("a", "This is an HTML node", None, props)
        result =  node.props_to_html()
        self.assertEqual(result, ' href="https://www.google.com" target="_blank"')

    def test_NoneProps(self):
        node = HTMLNode()
        result = node.props_to_html()
        self.assertEqual(result, "")

    def test_EmptyProps(self):
        node = HTMLNode({})
        result = node.props_to_html()
        self.assertEqual(result, "")
