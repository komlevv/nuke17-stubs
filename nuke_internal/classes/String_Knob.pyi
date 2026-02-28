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

class String_Knob(Knob):
    """
    A knob which holds a string value. Appears as a text entry field in a Node panel.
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
    def getText(self, oc=None) -> Any:
        """
        self.getText(oc) -> string

        Get the non-evaluated value of this knob - also see `value()`
        @param oc: Optional parameter specifying the output context.
        Return text associated with knob.
        """
        ...
    def setValue(self, val, view=None='default') -> None:
        """
        self.setValue(val, view='default') -> None

        Set value of knob.
        @param val: The new value.
        @param view: Optional parameter specifying which view to set the value for. If omitted, the value will be set for the default view.
        @return: None
        """
        ...
    def value(self, oc=None) -> str:
        """
        self.value(oc) -> str

        Get the evaluated value of this knob as a string - also see `getText()`.
        @param oc: Optional parameter specifying the output context.
        @return: String value.
        """
        ...
    def value(self, oc=None) -> str:
        """
        self.value(oc) -> str

        Get the evaluated value of this knob as a string - also see `getText()`.
        @param oc: Optional parameter specifying the output context.
        @return: String value.
        """
        ...
    def setValue(self, val, view=None='default') -> None:
        """
        self.setValue(val, view='default') -> None

        Set value of knob.
        @param val: The new value.
        @param view: Optional parameter specifying which view to set the value for. If omitted, the value will be set for the default view.
        @return: None
        """
        ...
    def splitView(self, view=None) -> None:
        """
        self.splitView(view) -> None.
        Split the view away from the current knob value.
        @param view: Optional view. Default is current view.
        @return: None.
        """
        ...
    def unsplitView(self, view=None) -> None:
        """
        self.unsplitView(view) -> None.
        Unsplit the view so that it shares a value with other views.
        @param view: Optional view. Default is current view.
        @return: None.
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
    visible: Any = None
    warning: Any = None
