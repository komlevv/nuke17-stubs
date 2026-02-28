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

class Vec4_Knob(Array_Knob):
    """
    A knob that stores 4 numbers with custom labels.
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
    def names(self,n) -> Any:
        """
        names(n) -> string

        Return name for dimension n. The argument n is an integer.
        """
        ...
    def x(self,oc) -> Any:
        """
        x(oc) -> float

        Return value for x. The optional oc argument is an OutputContext
        """
        ...
    def y(self,oc) -> Any:
        """
        y(oc) -> float

        Return value for y. The optional oc argument is an OutputContext
        """
        ...
    def z(self,oc) -> Any:
        """
        z(oc) -> float

        Return value for z. The optional oc argument is an OutputContext
        """
        ...
    def w(self,oc) -> Any:
        """
        w(oc) -> float

        Return value for w. The optional oc argument is an OutputContext
        """
        ...
    def x_at(self,t) -> Any:
        """
        x_at(t) -> float

        Return value for x at a time t. The optional t is a float.
        """
        ...
    def y_at(self,t) -> Any:
        """
        y_at(t) -> float

        Return value for y at a time t. The optional t is a float.
        """
        ...
    def z_at(self,t) -> Any:
        """
        z_at(t) -> float

        Return value for z at a time t. The optional t is a float.
        """
        ...
    def w_at(self,t) -> Any:
        """
        w_at(t) -> float

        Return value for w at a time t. The optional t is a float.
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
