import unittest
from htmlnode import ParentNode, LeafNode, HTMLNode



class TestParentNode(unittest.TestCase):

    def test_to_html(self):
        node = LeafNode("p", "Hello, World!")
        self.assertEqual(node.to_html(), "<p>Hello, World!</p>")


    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")


    def test_to_html_with_props(self):
        child_node = LeafNode("span", "child", props={"class": "child-class"})
        parent_node = ParentNode("div", [child_node], props={"id": "parent-id"})
        self.assertEqual(parent_node.to_html(), '<div id="parent-id"><span class="child-class">child</span></div>')

    def test_repr(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], props={"id": "parent-id"})
        expected_repr = "HTMLNode(tag=div, value=None, children=[LeafNode(tag=span, value=child, props={})], props={'id': 'parent-id'})"
        self.assertEqual(repr(parent_node), expected_repr)

    def test_to_html_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_no_children(self):
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_to_html_value_none(self):
        parent_node = ParentNode("div", [LeafNode("span", "child")])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_multiple_children(self):
        child_node1 = LeafNode("span", "child1")
        child_node2 = LeafNode("span", "child2")
        parent_node = ParentNode("div", [child_node1, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span>child1</span><span>child2</span></div>")

    def test_to_html_with_nested_children(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_to_html_with_props_and_nested_children(self):
        grandchild_node = LeafNode("b", "grandchild", props={"class": "grandchild-class"})
        child_node = ParentNode("span", [grandchild_node], props={"id": "child-id"})
        parent_node = ParentNode("div", [child_node], props={"class": "parent-class"})
        self.assertEqual(parent_node.to_html(), '<div class="parent-class"><span id="child-id"><b class="grandchild-class">grandchild</b></span></div>')

    def test_repr_with_nested_children(self):
        grandchild_node = LeafNode("b", "grandchild", props={"class": "grandchild-class"})
        child_node = ParentNode("span", [grandchild_node], props={"id": "child-id"})
        parent_node = ParentNode("div", [child_node], props={"class": "parent-class"})
        expected_repr = "HTMLNode(tag=div, value=None, children=[HTMLNode(tag=span, value=None, children=[LeafNode(tag=b, value=grandchild, props={'class': 'grandchild-class'})], props={'id': 'child-id'})], props={'class': 'parent-class'})"
        self.assertEqual(repr(parent_node), expected_repr)

    def test_to_html_with_empty_props(self):
        child_node = LeafNode("span", "child", props={})
        parent_node = ParentNode("div", [child_node], props={})
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_none_props(self):
        child_node = LeafNode("span", "child", props=None)
        parent_node = ParentNode("div", [child_node], props=None)
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_mixed_props(self):
        child_node1 = LeafNode("span", "child1", props={"class": "child1-class"})
        child_node2 = LeafNode("span", "child2", props={})
        parent_node = ParentNode("div", [child_node1, child_node2], props={"id": "parent-id"})
        self.assertEqual(parent_node.to_html(), '<div id="parent-id"><span class="child1-class">child1</span><span>child2</span></div>')

    def test_to_html_with_deeply_nested_children(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    

    