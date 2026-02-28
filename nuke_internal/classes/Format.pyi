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

class Format(object):
    """
    A format.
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
    def name(self,) -> Any:
        """
        self.name() -> string

        Returns the user-visible name of the format.
        """
        ...
    def setName(self,name) -> Any:
        """
        self.setName(name) -> None

        Set name of this format. The name parameter is the new name for the format.
        """
        ...
    def width(self,) -> Any:
        """
        self.width() -> int

        Return the width of image file in pixels.
        """
        ...
    def setWidth(self,newWidth) -> Any:
        """
        self.setWidth(newWidth) -> None

        Set the width of image file in pixels.newWidth is the new width for the image; it should be a positive integer.
        """
        ...
    def height(self,) -> Any:
        """
        self.height() -> int

        Return the height of image file in pixels.
        """
        ...
    def setHeight(self,newHeight) -> Any:
        """
        self.setHeight(newHeight) -> None

        Set the height of image file in pixels. newHeight is the new height for the image; it should be a positive integer.
        """
        ...
    def x(self,) -> Any:
        """
        self.x() -> int

        Return the left edge of image file in pixels.
        """
        ...
    def setX(self,newX) -> Any:
        """
        self.setX(newX) -> None

        Set the left edge of image file in pixels. newX is the new left edge for the  image; it should be a positive integer.
        """
        ...
    def y(self,) -> Any:
        """
        self.y() -> int

        Return the bottom edge of image file in pixels.
        """
        ...
    def setY(self,newY) -> Any:
        """
        self.setY(newY) -> None

        Set the bottom edge of image file in pixels. newY is the new bottom edge for the image; it should be a positive integer.
        """
        ...
    def r(self,) -> Any:
        """
        self.r() -> int

        Return the right edge of image file in pixels.
        """
        ...
    def setR(self,newR) -> Any:
        """
        self.setR(newR) -> None

        Set the right edge of image file in pixels. newR is the new right edge for the image; it should be a positive integer.
        """
        ...
    def t(self,) -> Any:
        """
        self.t() -> int

        Return the top edge of image file in pixels.
        """
        ...
    def setT(self,newT) -> Any:
        """
        self.setT(newT) -> None

        Set the top edge of image file in pixels. newY is the new top edge for the image; it should be a positive integer.
        """
        ...
    def pixelAspect(self,) -> Any:
        """
        self.pixelAspect() -> float

        Returns the pixel aspect ratio (pixel width divided by pixel height) for this format.
        """
        ...
    def setPixelAspect(self,aspectRatio) -> Any:
        """
        self.setPixelAspect(aspectRatio) -> None

        Set a new pixel aspect ratio for this format. The aspectRatio parameter is the new ratio, found by dividing the desired pixel width by the desired pixel height.
        """
        ...
    def add(self,name) -> Any:
        """
        self.add(name) -> None

        Add this instance to a list of "named" formats. The name parameter is the name of the list to add the format to.
        """
        ...
    def fromUV(self, u:int|float, v:int|float) -> Iterable:
        """
        self.fromUV(u, v) -> [x, y]

        Transform a UV coordinate in the range 0-1 into the format's XY range. Returns a list containing the x and y coordinates.

        @param u: The U coordinate.
        @param v: The V coordinate.
        @return: [x, y]
        """
        ...
    def toUV(self, x:int|float, y:int|float) -> Iterable:
        """
        self.toUV(x, y) -> (u, v)

        Back-transform an XY coordinate in the format's space into UV space.

        @param x: The X coordinate.
        @param y: The Y coordinate.
        @return: [u, v].
        """
        ...
    def scaled(self, sx:int|float, sy, tx, ty) -> Format:
        """
        scaled(sx, sy, tx, ty) -> Format

        Scale and translate this format by sx, sy, tx and ty.

        @param sx: Scale factor in X.@param sy: Scale factor in Y.@param tx: Offset factor in X.@param ty: Offset factor in Y.@return: Format.
        """
        ...
