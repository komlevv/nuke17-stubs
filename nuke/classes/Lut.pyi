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

class Lut(object):
    """
    Lut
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
    def isLinear(self,) -> Any:
        """
        self.isLinear() -> True if toByte(x) appears to return x*255, False otherwise.
        """
        ...
    def isZero(self,) -> Any:
        """
        self.isZero() -> True if toByte(0) returns a value <= 0, False otherwise.
        """
        ...
    def toByte(self,float) -> Any:
        """
        self.toByte(float) -> float.

        Converts floating point values to byte values in the range 0-255.
        """
        ...
    def fromByte(self,float) -> Any:
        """
        self.fromByte(float) -> float.

        Converts byte values in the range 0-255 to floating point.
        """
        ...
    def toByte(self,float) -> Any:
        """
        self.toByte(float) -> float.

        Converts floating point values to byte values in the range 0-255.
        """
        ...
    def fromByte(self,float) -> Any:
        """
        self.fromByte(float) -> float.

        Converts byte values in the range 0-255 to floating point.
        """
        ...
    def toFloat(self,src, alpha) -> Any:
        """
        toFloat(src, alpha) -> float list.

        Convert a sequence of floating-point values to to_byte(x)/255.
        Alpha is an optional argument and if present unpremultiply by alpha, convert, and then multiply back.
        """
        ...
    def fromFloat(self,src, alpha) -> Any:
        """
        fromFloat(src, alpha) -> float list.

        Convert a sequence of floating-point values to from_byte(x*255).
        Alpha is an optional argument and if present unpremultiply by alpha, convert, and then multiply back.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
