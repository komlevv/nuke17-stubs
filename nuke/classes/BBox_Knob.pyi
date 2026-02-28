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

class BBox_Knob(Array_Knob):
    """
    A knob which holds a bounding box.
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
    def names(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return name for dimension 'i'
        """
        ...
    def value(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return value for dimension 'i'
        """
        ...
    def x(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return value for X position.
        """
        ...
    def setX(self,*args: Any, **kwargs: Any) -> Any:
        """
        Set value for X position.
        """
        ...
    def y(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return value for Y position.
        """
        ...
    def setY(self,*args: Any, **kwargs: Any) -> Any:
        """
        Set value for Y position.
        """
        ...
    def r(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return value for R extent.
        """
        ...
    def setR(self,*args: Any, **kwargs: Any) -> Any:
        """
        Set value for R extent.
        """
        ...
    def t(self,*args: Any, **kwargs: Any) -> Any:
        """
        Return value for T extent.
        """
        ...
    def setT(self,*args: Any, **kwargs: Any) -> Any:
        """
        Set value for T extent.
        """
        ...
    def toDict(self,) -> dict:
        """
        self.toDict() -> dict.

        Returns the bounding box as a dict with x, y, r, and t keys.
        @return: dict with x, y, r and t keys
        """
        ...
    def fromDict(self, box:dict) -> None:
        """
        self.fromDict(box) -> None

        Set the bounding box from the given box.
        @param box: Dictionary containing the x, y, r and t keys.
        @return: None
        """
        ...
    Class: Any = None
    ClassID: Any = None
    animation: Any = None
    animations: Any = None
    array: Any = None
    arraySize: Any = None
    clearAnimated: Any = None
    clearFlag: Any = None
    copyAnimation: Any = None
    copyAnimations: Any = None
    critical: Any = None
    debug: Any = None
    defaultValue: Any = None
    deleteAnimation: Any = None
    dimensions: Any = None
    enabled: Any = None
    error: Any = None
    frame: Any = None
    fromScript: Any = None
    fullyQualifiedName: Any = None
    getAuthorMode: Any = None
    getAuthorModes: Any = None
    getDerivative: Any = None
    getFlag: Any = None
    getIntegral: Any = None
    getKeyIndex: Any = None
    getKeyList: Any = None
    getKeyTime: Any = None
    getNthDerivative: Any = None
    getNumKeys: Any = None
    getValue: Any = None
    getValueAt: Any = None
    hasExpression: Any = None
    height: Any = None
    isAnimated: Any = None
    isKey: Any = None
    isKeyAt: Any = None
    label: Any = None
    makeWidget: Any = None
    max: Any = None
    maximum: Any = None
    min: Any = None
    minimum: Any = None
    name: Any = None
    node: Any = None
    notDefault: Any = None
    removeKey: Any = None
    removeKeyAt: Any = None
    resetToDefault: Any = None
    resize: Any = None
    setAnimated: Any = None
    setAuthorMode: Any = None
    setDefaultValue: Any = None
    setEnabled: Any = None
    setExpression: Any = None
    setFlag: Any = None
    setKeyAt: Any = None
    setLabel: Any = None
    setName: Any = None
    setRange: Any = None
    setSingleValue: Any = None
    setTooltip: Any = None
    setValue: Any = None
    setValueAt: Any = None
    setVisible: Any = None
    singleValue: Any = None
    splitView: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    tooltip: Any = None
    unsplitView: Any = None
    valueAt: Any = None
    vect: Any = None
    visible: Any = None
    warning: Any = None
    width: Any = None
