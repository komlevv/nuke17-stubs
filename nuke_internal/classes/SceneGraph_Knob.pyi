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

class SceneGraph_Knob(Unsigned_Knob):
    """
    Displays a list of items as a hierarchy.
    The hierarchy is specified using back or forward slashes within the item names
    to specify their level in the tree. Handles multiple selection of items within the tree.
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
    def getItems(self,) -> Any:
        """
        self.getItems() -> tuple of strings (name, type) 

        Returns a tuple of string tuples (name, type).
        """
        ...
    def setItems(self, *args, autoSelect:bool=False) -> None:
        """
        self.setItems([(name1, type1), (name2, type2), ...], autoSelect=false) -> None

        Sets the list of items that can be selected on the knob.

        :param items: sequence of string tuples (name, type) .
        :param autoSelect: If True, all items are automatically set as imported and selected.
        :return: None.
        """
        ...
    def addItems(self, *args, autoSelect:bool=False) -> None:
        """
        self.addItems([(name1, type1), (name2, type2), ...], autoSelect=false) -> None\n

        Adds to the existing list of items that can be selected on the knob.

        :param items: sequence of string tuples (name, type) .
        :param autoSelect: If True, all items are automatically set as selected.
        :return: None.
        """
        ...
    def removeItems(self,*args) -> Any:
        """
        self.removeItems([name1, name2, ...]) -> None

        Removes a list of string names from the knob.
        """
        ...
    def getSelectedItems(self,) -> list:
        """
        self.getSelectedItems() -> list

        :return: list of strings containing all currently selected items in the knob.
        """
        ...
    def setSelectedItems(self, *args) -> None:
        """
        self.setSelectedItems([name1, name2, ...]) -> None

        :param items: sequence of strings - names of the items in the list .
        :return: None.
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
    value: Any = None
    valueAt: Any = None
    vect: Any = None
    visible: Any = None
    warning: Any = None
    width: Any = None
