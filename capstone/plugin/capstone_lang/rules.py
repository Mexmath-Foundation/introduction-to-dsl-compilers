"""Capstone: the semantic constraints of your language.

Every constraint in the "Constraints" table of DESIGN.md that the grammar does not
enforce is a function here, registered on the metamodel by ``register``:

* an **object processor** checks one object as soon as textX has built it
  (``mm.register_obj_processors({"Rule": check_rule})``); it must return ``None``;
* a **model processor** checks the whole program after it is built
  (``mm.register_model_processor(check_program)``), in the order of registration,
  which is the order of the constraints table.

A violation is a ``TextXSemanticError`` raised with ``get_location(obj)`` of the object
the user has to fix (Topic 6, "The errors"). Never check after ``model_from_file``
returns: that loses the position and skips ``textx check``.
"""

from textx import get_location
from textx.exceptions import TextXSemanticError


def register(mm):
    """Attach every rule to the metamodel ``mm``; called by ``capstone_lang.metamodel``."""
    mm.register_obj_processors({})  # {"Rule": check_rule, ...}: constraints on one object
    # mm.register_model_processor(check_...)  # one call per whole-program constraint, in order


# Example of the shape (delete once you have your own):
#
# def check_unique_names(model, metamodel):
#     seen = {}
#     for item in model.items:
#         if item.name in seen:
#             raise TextXSemanticError(
#                 f'"{item.name}" is declared twice', **get_location(item)
#             )
#         seen[item.name] = item

__all__ = ["TextXSemanticError", "get_location", "register"]
