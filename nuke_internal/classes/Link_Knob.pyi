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

class Link_Knob(Knob):
    """
    Link_Knob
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
    def value(self,) -> Any:
        """
        value() -> string

        Return value of knob.
        """
        ...
    def setValue(self,) -> Any:
        """
        setValue() -> None

        Set value of knob.
        """
        ...
    def setLink(self,s) -> Any:
        """
        setLink(s) -> None
        """
        ...
    def makeLink(self,s, t) -> Any:
        """
        makeLink(s, t) -> None
        """
        ...
    def getLinkedKnob(self,) -> Any:
        """
        getLinkedKnob() -> knob
        """
        ...
    def getLink(self,) -> Any:
        """
        getLink() -> s
        """
        ...
    def applyOverride(self,) -> Any:
        """
        applyOverride() -> bool
        This function only affects link knobs that are placed on a LiveGroup node. It replaces the value of the linked knob in the live group with the value set in the LiveGroup node.
        """
        ...
    def revertOverride(self,) -> Any:
        """
        revertOverride() -> bool
        This function only affects link knobs that are placed on a LiveGroup node. When called the LinkKnob will revert to the linked knob value and will follow it after reloads.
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
    getValue: Any = None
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
    visible: Any = None
    warning: Any = None
