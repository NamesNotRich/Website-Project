import unittest
from htmlnode import HTMLNode, LeafNode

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

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
            )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(p, What a strange world, children: None, {'class': 'primary'})"
            )

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_repr(self):
        node = LeafNode(
            "h1",
            "This is a leaf node",
            {"href": "https://www.boot.dev"}
            )
        self.assertEqual(
            node.__repr__(),
            "LeafNode(h1, This is a leaf node, {'href': 'https://www.boot.dev'})"
            )


if __name__ == "__main__":
    unittest.main()
