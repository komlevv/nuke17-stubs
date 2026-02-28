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

class FreeType_Knob(Knob):
    """
    A knob which holds a font family and style name.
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
    def getValue(self,) -> str:
        """
        self.getValue() -> [String, String]

        Returns the font family/style on this knob.

        :return: [String, String].
        """
        ...
    def setValue(self, family:str, style:str) -> None:
        """
        self.setValue(family,style) -> None.

        Change font family/style with a new one.

        :param family: String of the font family name.
        :param style: String of the font style name.
        :param filename: Font filename.
        :param index: Face index.
        :raises: It raises an exception if the font is not available.
        :return: None.
        """
        ...
    Class: Any = None
    ClassID: Any = None
    clearAnimated: Any = None
    clearFlag: Any = None
    critical: Any = None
    debug: Any = None
    enabled: Any = None
    error: Any = None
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
    getValueAt: Any = None
    hasExpression: Any = None
    isAnimated: Any = None
    isKey: Any = None
    isKeyAt: Any = None
    label: Any = None
    makeWidget: Any = None
    name: Any = None
    node: Any = None
    notDefault: Any = None
    removeKey: Any = None
    removeKeyAt: Any = None
    resetToDefault: Any = None
    setAnimated: Any = None
    setAuthorMode: Any = None
    setEnabled: Any = None
    setExpression: Any = None
    setFlag: Any = None
    setLabel: Any = None
    setName: Any = None
    setTooltip: Any = None
    setValueAt: Any = None
    setVisible: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    tooltip: Any = None
    value: Any = None
    visible: Any = None
    warning: Any = None
