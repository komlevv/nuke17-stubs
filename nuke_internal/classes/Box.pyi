"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class Box(object):
    """
    A 2-dimensional rectangle. Described by left, right, top and bottom coords (width and height are calculated as necessary).
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def x(self,) -> Any:
        """
        self.x() -> int

        The left edge of the box.
        """
        ...
    def setX(self,n) -> Any:
        """
        self.setX(n) -> None

        Set the left edge. The parameter n is an integer.
        """
        ...
    def y(self,) -> Any:
        """
        self.y() -> int

        Return the bottom edge.
        """
        ...
    def setY(self,n) -> Any:
        """
        self.setY(n) -> None

        Set the bottom edge. The parameter n is an integer.
        """
        ...
    def r(self,) -> Any:
        """
        self.r() -> int

        Return the right edge of the box.
        """
        ...
    def setR(self,n) -> Any:
        """
        self.setR(n) -> None

        Set the right edge. The parameter n is an integer.
        """
        ...
    def t(self,) -> Any:
        """
        self.t() -> int

        Return top edge.
        """
        ...
    def setT(self,n) -> Any:
        """
        self.setT(n) -> None

        Set top edge.
        """
        ...
    def w(self,) -> Any:
        """
        self.w() -> int

        Return width.
        """
        ...
    def setW(self,n) -> Any:
        """
        self.setW(n) -> None

        Set width by moving right edge.
        """
        ...
    def h(self,) -> Any:
        """
        self.h() -> int

        Return height.
        """
        ...
    def setH(self,n) -> Any:
        """
        self.setH(n) -> None

        Set height by moving top edge.
        """
        ...
    def centerX(self,) -> Any:
        """
        self.centerX() -> float

        Return center in X.
        """
        ...
    def centerY(self,) -> Any:
        """
        self.centerY() -> float

        Return height in Y.
        """
        ...
    def set(self,x, y, r, t) -> Any:
        """
        self.set(x, y, r, t) -> None

        Set all values at once.
        """
        ...
    def isConstant(self,) -> Any:
        """
        self.isConstant() -> True if box is 1x1 in both directions, False otherwise.
        """
        ...
    def clear(self,) -> Any:
        """
        self.clear() -> None.

        Set to is_constant().
        """
        ...
    def move(self,dx, dy) -> Any:
        """
        self.move(dx, dy) -> None.

        Move all the sides and thus the entire box by the given deltas.
        """
        ...
    def pad(self,dx, dy, dr, dt) -> Any:
        """
        self.pad(dx, dy, dr, dt) -> None.

        Move all the sides and thus the entire box by the given deltas.
        """
        ...
    def clampX(self,x) -> Any:
        """
        self.clampX(x) -> int.

        Return x restricted to pointing at a pixel in the box.
        """
        ...
    def clampY(self,y) -> Any:
        """
        self.clampY(y) -> int.

        Return y restricted to pointing at a pixel in the box.
        """
        ...
    def merge(self,x, y, r, t) -> Any:
        """
        self.merge(x, y, r, t) -> None.

        Merge with the given edges.
        """
        ...
    def intersect(self,x, y, r, t) -> Any:
        """
        self.intersect(x, y, r, t) -> None.

        Intersect with the given edges.
        """
        ...
