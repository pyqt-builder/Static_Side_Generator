import unittest 
from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_initialization(self):
        node = HTMLNode(tag="div", value="Hello", children=[], props={"class": "my-class"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Hello")
        self.assertEqual(node.children, [])
        self.assertEqual(node.props, {"class": "my-class"})

    def test_props_to_html_empty(self):
        node = HTMLNode(tag="div")
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_with_props(self):
        node = HTMLNode(tag="div", props={"class": "my-class", "id": "my-id"})
        expected_html = ' class="my-class" id="my-id"'
        self.assertEqual(node.props_to_html(), expected_html)

    def test_repr(self):
        node = HTMLNode(tag="div", value="Hello", children=[], props={"class": "my-class"})
        expected_repr = "HTMLNode(tag=div, value=Hello, children=[], props={'class': 'my-class'})"
        self.assertEqual(repr(node), expected_repr)

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, World!")
        self.assertEqual(node.to_html(), "<p>Hello, World!</p>")

    def test_leaf_to_html_with_props(self):
        node = LeafNode("p", "Hello, World!", props={"class": "my-class"})
        self.assertEqual(node.to_html(), '<p class="my-class">Hello, World!</p>')

    def test_leaf_repr(self):
        node = LeafNode("p", "Hello, World!", props={"class": "my-class"})
        expected_repr = "LeafNode(tag=p, value=Hello, World!, props={'class': 'my-class'})"
        self.assertEqual(repr(node), expected_repr)

    def test_leaf_value_none(self):
        with self.assertRaises(ValueError):
            LeafNode("p", None)
    