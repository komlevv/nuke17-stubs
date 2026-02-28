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

class CascadingEnumeration_Knob(Enumeration_Knob):
    """
    Stores a single value between 0 and some maximum, and manages a
    set of keywords visible to the user. The words themselves are
    displayed on a pulldown list in the user interface, and are written
    to the saved scripts (so that the numerical values can change). To 
    create cascading submenus simply use the forward slash ( '/' ) 
    e.g. menu/item1self.__init__(name, label, items) -> None
    @param name: Name.
    @param label: Label.
    @param items: List of strings.
    Example:
    k = nuke.Enumeration_Knob('MyEnumKnobName', 'MyEnumKnobLabel', ['menu1/label1', 'label2'])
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
    enumName: Any = None
    error: Any = None
    frame: Any = None
    fromScript: Any = None
    fullyQualifiedName: Any = None
    getAuthorMode: Any = None
    getAuthorModes: Any = None
    getDerivative: Any = None
    getDisplayStrFromID: Any = None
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
    numValues: Any = None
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
    setValues: Any = None
    setVisible: Any = None
    singleValue: Any = None
    splitView: Any = None
    toScript: Any = None
    toScriptPrefix: Any = None
    tooltip: Any = None
    unsplitView: Any = None
    value: Any = None
    valueAt: Any = None
    values: Any = None
    vect: Any = None
    visible: Any = None
    warning: Any = None
    width: Any = None
