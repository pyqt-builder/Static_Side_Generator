import unittest

from inline_markdown import (
    split_nodes_delimiter, 
    extract_markdown_images, 
    extract_markdown_links,
    split_nodes_image,
    split_nodes_links,
    text_to_textnodes
)
from textnode import TextNode, TextType



class TestInlineMarkdown(unittest.TestCase):
    def test_delim_bold(self):
        node = TextNode("This is text with a **bolded** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold_double(self):
        node = TextNode(
            "This is text with a **bolded** word and **another**", TextType.TEXT
        )
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word and ", TextType.TEXT),
                TextNode("another", TextType.BOLD),
            ],
            new_nodes,
        )
    def test_delim_bold_multiword(self):
        node = TextNode(
            "This is text with a **bolded word** and **another**", TextType.TEXT
        )
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded word", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("another", TextType.BOLD),
            ],
            new_nodes,
        )

    def test_delim_italic(self):
        node = TextNode("This is text with an _italic_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delim_bold_and_italic(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            new_nodes,
        )

    def test_delim_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.Code_text)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.Code_text),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_extract_markdown_images(self):
        text = "This is an image ![alt text](image_url) in the text."
        matches = extract_markdown_images(text)
        self.assertEqual(matches, [("alt text", "image_url")])


    def test_extract_markdown_links(self):
        text = "This is a link [link text](link_url) in the text."
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link text", "link_url")])

    def test_extract_markdown_links_with_image(self):
        text = "This is a link [link text](link_url) and an image ![alt text](image_url) in the text."
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link text", "link_url")])

    def test_extract_markdown_links_with_multiple_links(self):
        text = "This is a link [link text](link_url) and another link [another link](another_link_url) in the text."
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link text", "link_url"), ("another link", "another_link_url")])

    def test_extract_markdown_links_with_multiple_links_and_images(self):
        text = "This is a link [link text](link_url), another link [another link](another_link_url) and an image ![alt text](image_url) in the text."
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link text", "link_url"), ("another link", "another_link_url")])

    def test_extract_markdown_links_with_image_and_multiple_links(self):
        text = "This is an image ![alt text](image_url), a link [link text](link_url) and another link [another link](another_link_url) in the text."
        matches = extract_markdown_links(text)
        self.assertEqual(matches, [("link text", "link_url"), ("another link", "another_link_url")])

    def test_split_nodes_images(self):
        node = TextNode("This is an image ![alt text](image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_images_with_multiple_images(self):
        node = TextNode("This is an image ![alt text](image_url) and another image ![another alt text](another_image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(" and another image ", TextType.TEXT),
                TextNode("another alt text", TextType.IMAGE, url="another_image_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_images_with_link(self):
        node = TextNode("This is an image ![alt text](image_url) and a link [link text](link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(" and a link [link text](link_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def  test_split_nodes_images_with_multiple_links(self):
        node = TextNode("This is an image ![alt text](image_url), a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(", a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links_with_image(self):
        node = TextNode("This is a link [link text](link_url) and an image ![alt text](image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(" and an image ![alt text](image_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_images_with_link_and_multiple_links(self):
        node = TextNode("This is an image ![alt text](image_url), a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(", a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_images_with_multiple_links_and_images(self):
        node = TextNode("This is an image ![alt text](image_url), a link [link text](link_url), another link [another link](another_link_url) and another image ![another alt text](another_image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(", a link [link text](link_url), another link [another link](another_link_url) and another image ", TextType.TEXT),
                TextNode("another alt text", TextType.IMAGE, url="another_image_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_images_with_multiple_images_and_links(self):
        node = TextNode("This is an image ![alt text](image_url), another image ![another alt text](another_image_url), a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is an image ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, url="image_url"),
                TextNode(", another image ", TextType.TEXT),
                TextNode("another alt text", TextType.IMAGE, url="another_image_url"),
                TextNode(", a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links(self):
        node = TextNode("This is a link [link text](link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links_with_multiple_links(self):
        node = TextNode("This is a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(" and another link ", TextType.TEXT),
                TextNode("another link", TextType.LINK, url="another_link_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links_with_multiple_links_and_images(self):
        node = TextNode("This is a link [link text](link_url), another link [another link](another_link_url) and an image ![alt text](image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(", another link ", TextType.TEXT),
                TextNode("another link", TextType.LINK, url="another_link_url"),
                TextNode(" and an image ![alt text](image_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links_with_image_and_multiple_links(self):
        node = TextNode("This is an image ![alt text](image_url), a link [link text](link_url) and another link [another link](another_link_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is an image ![alt text](image_url), a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(" and another link ", TextType.TEXT),
                TextNode("another link", TextType.LINK, url="another_link_url"),
                TextNode(" in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_nodes_links_with_multiple_images_and_links(self):
        node = TextNode("This is an image ![alt text](image_url), a link [link text](link_url), another link [another link](another_link_url) and another image ![another alt text](another_image_url) in the text.", TextType.TEXT)
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is an image ![alt text](image_url), a link ", TextType.TEXT),
                TextNode("link text", TextType.LINK, url="link_url"),
                TextNode(", another link ", TextType.TEXT),
                TextNode("another link", TextType.LINK, url="another_link_url"),
                TextNode(" and another image ![another alt text](another_image_url) in the text.", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_text_to_textnodes(self):
        text = "This is **bold** text, *italic* text, `code` text, ![alt](image_url) and [link](link_url)."
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text, ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text, ", TextType.TEXT),
                TextNode("code", TextType.Code_text),
                TextNode(" text, ", TextType.TEXT),
                TextNode("alt", TextType.IMAGE, url="image_url"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, url="link_url"),
                TextNode(".", TextType.TEXT),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_with_nested(self):
        text = "This is **bold and *italic* text** with `code` and ![alt](image_url) and [link](link_url)."
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold and *italic* text", TextType.BOLD),
                TextNode(" with ", TextType.TEXT),
                TextNode("code", TextType.Code_text),
                TextNode(" and ", TextType.TEXT),
                TextNode("alt", TextType.IMAGE, url="image_url"),
                TextNode(" and ", TextType.TEXT),
                TextNode("link", TextType.LINK, url="link_url"),
                TextNode(".", TextType.TEXT),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_with_unmatched_delimiters(self):
        text = "This is **bold and *italic* text with unmatched delimiters."
        with self.assertRaisesRegex(Exception, "missing closing delimiter"):
            text_to_textnodes(text)

    def test_text_to_textnodes_with_multiple_links_and_images(self):
        text = "This is a [link1](url1) and ![image1](img_url1), and another [link2](url2) and ![image2](img_url2)."
        self.assertListEqual(
            [
                TextNode("This is a ", TextType.TEXT),
                TextNode("link1", TextType.LINK, url="url1"),
                TextNode(" and ", TextType.TEXT),
                TextNode("image1", TextType.IMAGE, url="img_url1"),
                TextNode(", and another ", TextType.TEXT),
                TextNode("link2", TextType.LINK, url="url2"),
                TextNode(" and ", TextType.TEXT),
                TextNode("image2", TextType.IMAGE, url="img_url2"),
                TextNode(".", TextType.TEXT),
            ],
            text_to_textnodes(text),
        )

    def test_text_to_textnodes_with_no_markdown(self):
        text = "This is a plain text with no markdown."
        self.assertListEqual([TextNode(text, TextType.TEXT)], text_to_textnodes(text))


if __name__ == "__main__":
    unittest.main()