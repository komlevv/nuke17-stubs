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

class MultiView_Knob(Knob):
    """
    MultiView_Knob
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
    def fromScript(self,s) -> Any:
        """
        fromScript(s) -> True if succeeded, False otherwise.

        Initialise from script s.
        """
        ...
    def fromScript(self,s) -> Any:
        """
        fromScript(s) -> True if succeeded, False otherwise.

        Initialise from script s.
        """
        ...
    def toScriptPrefixUserKnob(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
    def toScript(self,quote, context=None) -> Any:
        """
        toScript(quote, context=current) -> string.

        Return the value of the knob in script syntax.
        Pass True for quote to return results quoted in {}.
        Pass None for context to get results for all views and key times (as stored in a .nk file).
        """
        ...
    def toScript(self,quote, context=None) -> Any:
        """
        toScript(quote, context=current) -> string.

        Return the value of the knob in script syntax.
        Pass True for quote to return results quoted in {}.
        Pass None for context to get results for all views and key times (as stored in a .nk file).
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
    toScriptPrefix: Any = None
    tooltip: Any = None
    visible: Any = None
    warning: Any = None
