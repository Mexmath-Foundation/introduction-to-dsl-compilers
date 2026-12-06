"""Capstone: the translation(s) of your language.

At least one of visualize / interpret / generate, as a visitor over the model
(the ``Visitor`` below is the one of Topic 7) or as a Jinja2 template, with one
function per target that returns the produced text. ``__init__.py`` wraps each
function in a ``@generator`` so that ``textx generate --target <name>`` runs it.

Every piece of user text that lands in the output passes through an escaping
function named after the target (``c_string``, ``mermaid_text``, ``html_text`` ...):
the target language has a lexical layer of its own (Topic 7, slide 25).
"""


class Visitor:
    """Dispatch on the node's class name; walk containment attributes by default.

    ``visit(node)`` calls ``visit_<ClassName>(node)`` if the subclass defines it,
    else ``generic_visit``, which visits the node's children: its containment
    attributes (``_tx_attrs``), never its references. Methods may return values.
    """

    def visit(self, node):
        method = getattr(self, "visit_" + type(node).__name__, self.generic_visit)
        return method(node)

    def generic_visit(self, node):
        for attr in type(node)._tx_attrs.values():
            if attr.cont and not attr.is_base_type:
                value = getattr(node, attr.name)
                for child in value if attr.mult != "1" else [value]:
                    if child is not None:
                        self.visit(child)


def to_text(model) -> str:
    """The placeholder target: rename it (and its generator) after what it produces."""
    raise NotImplementedError
